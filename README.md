# LearnTAV website

Static site (plain HTML/CSS/JS, no build required to serve). Live at https://learntav.com.

## Preview
```
python3 -m http.server 8000     # then open http://localhost:8000
```

## Structure
- `index.html`, `education/`, `pricing/`, `enroll/`, `products/`, `consulting/`, `ai-tools/`, `resources/`, `about/`, `contact/`, `legal/`
- `assets/css/` tokens.css (brand palette from the logo, self-hosted fonts in `assets/fonts/`), modern.css (base), product.css (home, course and product components)
- `assets/js/` layout.js (shared header/footer), site-config.js (certificate price, contact), course.js (Vibe Coding 101 tabs, progress, certificate), product-page.js, builder.js (home hero demo), modern.js
- `data/products.json`: product list used by the home page and `/products/`
- `scripts/build/`: generators for the generated pages (`python3 scripts/build/build_all.py`)
- `scripts/check-site.mjs`: links, prices, banned claims, sitemap
- `tests/`: browser tests (need Playwright). `docs/`: plan and audit notes

## Settings you may change (`assets/js/site-config.js`)
The certificate price. After editing it, update `PRICE` in `scripts/build/pages_course.py` and the terms and contact pages, re-run the generators and run `node scripts/check-site.mjs`.

## Vibe Coding 101 (free video course)
Lessons are listed in `data/vibe-coding-101.json`. `"links"` names the products shown under it as "Links to products used in this video" (addresses: `LINKS` in `scripts/build/pages_course.py`). A lesson with no video shows a "Video coming soon" placeholder. When you replace a video, raise `VIDEO_V` in the same file. To publish one, add `<id>.mp4`, `<id>.jpg` and `<id>.vtt` to `assets/video/vibe-coding-101/`, set `"video": true` and `"length"`, and run the generators. The certificate's payment button is a placeholder.

## Rules we follow
No analytics, no payments on the site, no unverified testimonials or statistics. See `docs/AUDIT-NOTES.md`.

## Deploy
CSS and JS links carry a version (`?v=202612313`). When you change a CSS or JS file, replace that number everywhere (HTML, `scripts/build/*.py`, the two `@import` lines in `modern.css`), or returning visitors get new pages with old styles.
Static hosting from `main` (see CNAME). Commit and push only after review.
