# Articles site tools

`python3 -I _tools/build.py <repo folder>` regenerates every page, the home page cards, sitemap.xml, robots.txt, CNAME and favicon from the ARTICLES list in build.py. style.css and og.png are edited directly.

To add an article: append a new block to ARTICLES in build.py (same pattern: slug, title, description, eyebrow, body HTML with h2 headings and the AUDIT_BOX at the end), run the script, check the pages, commit and push to main. Pushing to main publishes the site, so push only after Marvin says publish.
