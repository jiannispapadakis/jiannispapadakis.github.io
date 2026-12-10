# jiannispapadakis.net

Static site (no build step needed to host). Same pages and URLs as the Wix site.

## Publish on GitHub Pages
1. Run `./download_images.sh` once on your computer (fills `images/` from your Wix site).
2. Create a GitHub repo, push all these files to `main`.
3. Repo > Settings > Pages > Deploy from branch `main` / root. Custom domain: `jiannispapadakis.net` (the `CNAME` file is already included). Tick "Enforce HTTPS" once it's available.
4. At your domain registrar set DNS:
   - `A` records for `@` -> 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `CNAME` for `www` -> `<your-github-username>.github.io`
5. Remove/disconnect the domain from Wix first if it is currently connected there.

## Editing
Text lives in `build.py`; run `python3 build.py` to regenerate. Styles in `style.css`.
The audio player on KEIN STUHL MUSIK is commented out in that page's source: add `audio/kein-stuhl-musik.mp3` and uncomment.
