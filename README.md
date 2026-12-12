# XLerate: reviewed build

Built, unmodified source of [omegarhovega/XLerate](https://github.com/omegarhovega/XLerate) (MIT).
Only the manifest address, the add-in ID and a content security policy are changed, by `make-live.py`.

Built from upstream commit `6acc607`.

GitHub Pages publishes this branch only. `master` is an untouched copy of upstream.
Keep GitHub Actions turned off: the upstream workflow would publish `master`.

## Update

1. Sync `master`, then review `git diff <last built commit>..master`, including `package-lock.json`.
2. In a temporary copy of `master`, in `XLerate/`: `npm ci --ignore-scripts`, then `npm run build`.
3. On this branch: `python3 -I make-live.py <path to XLerate/dist>`.
4. Update the commit above, review `git diff`, commit, tag and push.
5. Test on a dummy workbook. If `manifest.xml` changed, copy it into Excel's `wef` folder.
