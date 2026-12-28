"""Builds every page, in order. Run from redesign/: python -X utf8 -I ../content-sources/build.py
A step that fails (Windows now and then refuses a file write for a moment) is run again, up to four times."""
import subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).parent
for step in ("services_gen", "check_gen", "guides_gen", "pages_gen", "licenses_gen", "chrome", "keep_words"):
    for attempt in range(4):
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(HERE / f"{step}.py"), "."], capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0:
            print(step, r.stdout.strip()); break
        time.sleep(1.5)
    else:
        sys.exit(f"{step} failed:\n{r.stderr[-600:]}")
