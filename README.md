# jiannispapadakis.github.io

Static site (no build step needed to host). Pages and URLs mirror the old Wix site.

## Updating the site
1. Edit the files (text lives in `build.py`; run `python3 build.py` to regenerate the HTML), or edit an `index.html` directly for a small text change.
2. New or changed media goes in `images/` (run `compress_media.ps1` first for big files: GitHub blocks files over 100 MB).
3. In GitHub Desktop: write a summary, press **Commit to main**, then **Push origin**.
4. The site updates about 1-2 minutes later.
