// The moving gradient behind every page: 320 by 200 points, about 30 pictures a second. site.js starts it in a worker and tells it how far the page is scrolled.
// Flow(canvas, say) gives back a function that takes { y: screens scrolled, wide: shape of the window, held: paused, off: tab hidden, still: less motion }. say('on') follows the first picture, say('no') means it cannot run.
{
  const V = 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}', F = `precision highp float;uniform float A,t,s;
vec3 ramp(float k){vec3 a=vec3(.0010,.0008,.0085),b=vec3(.0012,.0045,.046),c=vec3(.0045,.050,.30),e=vec3(.045,.27,.66),f=vec3(.34,.80,.90);return k<.25?mix(a,b,k/.25):k<.52?mix(b,c,(k-.25)/.27):k<.78?mix(c,e,(k-.52)/.26):mix(e,f,min(1.,(k-.78)/.22));}
void main(){vec2 u=gl_FragCoord.xy/vec2(320.,200.),p=(u-.5)*vec2(A,1.);p.y-=s*.42;p+=.22*vec2(sin(p.y*2.3+t*1.4),cos(p.x*1.6-t*1.1+s*.5))+.08*vec2(sin(p.y*4.7-t*1.7+s),sin(p.x*3.7+t*1.3));
float a=.5+.5*sin(dot(p,vec2(.55,1.))*2.9+t*.9+.6),b=.5+.5*sin(dot(p,vec2(1.25,-.75))*1.9-t*.7+s*.8+1.4),e=smoothstep(.24,.56,abs(u.x-.5))*step(1.2,A);
e*=1.-.92*smoothstep(.46,.96,u.y)*(1.-smoothstep(.05,.45,s));float c=mix(.55,.74,smoothstep(.43,.54,abs(u.x-.5))*step(1.2,A)*e),k=.04+.40*pow(a,5.)+1.05*pow(a*b,2.1)+.24*e*(.35+.65*b)*b;k=c*(1.-exp(-k*1.25/c));
vec3 o=ramp(clamp(k,0.,1.));o=mix(12.92*o,1.055*pow(max(o,1e-5),vec3(1./2.4))-.055,step(.0031308,o));gl_FragColor=vec4(o,1.);}`;
  const Flow = (canvas, say) => {
    const g = canvas.getContext('webgl', { antialias: false }); if (!g) { say('no'); return () => {}; }
    const P = g.createProgram(); for (const [k, x] of [[g.VERTEX_SHADER, V], [g.FRAGMENT_SHADER, F]]) { const o = g.createShader(k); g.shaderSource(o, x); g.compileShader(o); g.attachShader(P, o); } g.linkProgram(P);
    if (!g.getProgramParameter(P, g.LINK_STATUS)) { say('no'); return () => {}; }
    g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    const at = g.getAttribLocation(P, 'a'); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0);
    const [A, t, s] = ['A', 't', 's'].map((n) => g.getUniformLocation(P, n)), frame = (f) => (self.requestAnimationFrame ? requestAnimationFrame(f) : setTimeout(() => f(performance.now()), 33));
    let now = null, sy = 0, time = 1, last = 0, busy = false;
    const paint = () => { g.uniform1f(A, now.wide); g.uniform1f(t, time); g.uniform1f(s, sy); g.drawArrays(g.TRIANGLES, 0, 3); };
    // The loop stops by itself when the tab is hidden, or when it is paused and the page has come to rest.
    const step = (n) => {
      const move = now.y - sy; if (now.off || (now.held && Math.abs(move) < 0.002)) { busy = false; return; }
      frame(step); const gone = n - last; if (gone < 32) return; last = n; if (!now.held) time += Math.min(gone, 100) * 0.0003; sy += move * 0.1; paint();
    };
    return (m) => {
      const first = !now, turned = first || now.wide !== m.wide; now = m; if (first) sy = m.still ? 0 : m.y; if (turned) paint(); if (first) say('on');
      if (!m.still && !busy) { busy = true; frame(step); }
    };
  };
  if (typeof document === 'undefined') { let tell = null; onmessage = ({ data }) => { if (data.canvas) tell = Flow(data.canvas, (m) => postMessage(m)); else tell(data); }; } else window.Flow = Flow;
}
