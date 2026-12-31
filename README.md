# Toh’s Sign website

The new website for Toh’s Sign, a business licensing consultancy in Kuala Lumpur, in English and Simplified Chinese.

The new site is a preview. It isn’t connected to WordPress, and the current website at [tohssign.com](https://tohssign.com) is not changed by anything in this repository.

## See the preview

| Version | Link |
|---|---|
| **Current version, English** | [try/6th-design](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/6th-design/) |
| **Current version, Chinese** | [try/6th-design/zh.html](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/6th-design/zh.html) |
| Earlier versions | [2nd](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/2nd-design/), [3rd](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/3rd-design/), [4th](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/4th-design/), [5th](https://cri3pyonion.github.io/Toh-s-Sign-Website/try/5th-design-3d/) |
| First version (`main`) | [site root](https://cri3pyonion.github.io/Toh-s-Sign-Website/) |

Work happens on the branch [`try/6th-design`](https://github.com/Cri3pyOnion/Toh-s-Sign-Website/tree/try/6th-design). `main` still holds the first version, so switch to that branch before you change anything.

## What’s on the new site

There are 86 pages, 43 in each language. The site opens in English; a visitor whose phone or computer is set to Chinese is taken to the Chinese page, and choosing EN or 中文 in the menu is remembered after that.

The pages:

- **36 license and approval pages**, in six groups: business premises; food, drink and entertainment; signboards and advertising; building and road works; food and other safety; industry compliance. Each has its own checklist of documents, steps and common questions.
- **Homepage**: the Kuala Lumpur skyline, then sections that move as you scroll. In “Find your license” six cards each show a 3D object (a shop building, a box of popcorn, a sign, a traffic cone, a burger and a set of gears). Pointing at a card or tapping it takes the object away and lists its licenses. The search box understands English, Chinese and common Malay words. After that come the six steps of an application, the Google rating beside a moving wall of reviews, the team as a 3D card deck, with a light on the glass that follows the mouse, and a simple contact section with WhatsApp, phone, email, the office address and opening hours. The contact page has a short form that writes the WhatsApp message, a 3D phone that shows it being written, and a map of the office (`assets/images/map.svg`, drawn from OpenStreetMap data, which has to stay credited on the page). The figures count up each time they come into view.
- **Alignment**: every page sits on 12 invisible column lines that stretch with the screen. Add `?lines` to any address to see them, and `?lines=off` to hide them again.
- **License check**, a few questions that point a visitor to the licenses they may need.
- **About, Contact, Privacy policy, Terms of service** and a “page not found” page.

It is plain HTML, CSS and JavaScript, with no framework and nothing to install. The fonts, images and 3D objects are served from the site itself. Every page also works without JavaScript, and visitors who ask their device for less motion get a still version.

## Folders

| Folder | What it holds |
|---|---|
| `redesign/` | The new website: every page, style sheet, script and image |
| `content-sources/` | The wording of the pages and the Python scripts that build them (on the working branch only) |
| `current-site/` | A saved copy of the homepage of the current tohssign.com |
| `theme/` | A starting point for a WordPress block theme. The new design hasn’t been moved into it yet |
| `tools/` | A small local web server, and the script that saves the copy in `current-site/` |

## Run it on your computer

You need Python 3 and Git.

```bash
git clone https://github.com/Cri3pyOnion/Toh-s-Sign-Website.git
cd Toh-s-Sign-Website
git switch try/6th-design
python tools/serve.py redesign 8081
```

Then open <http://localhost:8081>. To see the saved copy of the current website instead, run `python tools/serve.py current-site 8080` and open <http://localhost:8080>. Its forms and search don’t work, because they need the WordPress server.

## Change the content

Most pages are built from the files in `content-sources/`. Change the wording there, not in the finished HTML, because the next build replaces it. English and Chinese sit side by side in the same files, so update both.

| To change | Edit |
|---|---|
| Main license pages | `detail_content.py` |
| More license pages | `licenses_content.py`, `approvals_content.py` |
| Industry compliance pages | `guides_content.py` |
| How the sections of a license page are put together | `license_pages.py` |
| Common questions | `faq_content.py` |
| “What to send us first” lists | `prepare_content.py` |
| License check | `check_content.py` |
| Homepage, About, contact, menu, footer, reviews and client names | `site_text.py` |
| More of the About page | `about_text.json` |
| Privacy policy | `parts/privacy.html`, `parts/privacy-zh.html` |
| Terms of service | `parts/terms.html`, `parts/terms-zh.html` |
| License groups, their order and the search words | `directory.py` |
| The layout of every page | `build.py` |
| Sharing pictures | `redesign/assets/images/share-en.jpg` and `share-zh.jpg`, 1200 × 630 pictures of the front page |

The build also writes `robots.txt`, `sitemap.xml` and the tags that give a shared link its title, text and picture. All three use the address in `SITE` at the top of `build.py`, which is the preview address for now. Page descriptions come from the opening sentences of each page, cut back to a length that search results show in full.

Then rebuild every page:

```bash
python -X utf8 content-sources/build.py
```

If you change a CSS or JavaScript file, raise `VERSION` at the top of `build.py` before you build. Otherwise returning visitors may keep seeing the old file.

### Wording rules

- Keep license information general: no Malay license names, council names in checklists, fine amounts, deadlines or form numbers.
- Don’t show prices or official fees.
- Check facts against official sources before you publish them.

## Publish a preview

1. Commit and push to the `try/6th-design` branch.
2. On GitHub, open **Actions**, choose **Deploy redesign preview to Pages**, and run the workflow on `main`.

The workflow publishes `main` at the site root and every `try/<name>` branch under `/try/<name>/`. Pushing to a `try/` branch doesn’t publish it by itself.

## Before it replaces the current website

- [ ] The team confirms the facts on the license pages
- [ ] A fluent reader checks the Chinese pages
- [ ] Test on real iPhone and Android phones, and in Safari and Firefox
- [ ] Test with a screen reader
- [ ] Move the approved design to WordPress, on a staging copy first
- [ ] Change `SITE` in `build.py` to the final address, or let the WordPress SEO plugin take over the sharing tags, robots.txt and sitemap
- [ ] Remove the “keep search engines away” line from the top of every page, so the site can appear on Google
- [ ] Turn on the custom “page not found” page at the new host
- [ ] A lawyer reviews the terms of service
- [ ] Decide on visitor statistics
