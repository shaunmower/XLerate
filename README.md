# XLerate: reviewed build

Reviewed build of [omegarhovega/XLerate](https://github.com/omegarhovega/XLerate) (MIT), with our changes from the `custom` branch.
`make-live.py` sets the manifest address, the add-in ID and a content security policy.
`xlerate-settings.json` is a copy of `XLerate/src/core/customDefaults.json` on `custom`; `make-live.py` checks that the build contains it.

Built from `custom` commit `63aacdc` (upstream `6acc607`).

GitHub Pages publishes this branch only. `master` is an untouched copy of upstream.
Keep GitHub Actions turned off: the upstream workflow would publish `master`.

## Update

The full steps are in `FORK.md` on `custom`. In short:

1. On `custom`: `npm run ci:all` in `XLerate/`, then check `dist/*.js` for new network calls and web addresses.
2. On this branch: copy `customDefaults.json` over `xlerate-settings.json`, then `python3 -I make-live.py <path to XLerate/dist>`.
3. Update the commit above, review `git diff`, commit, tag `live-<upstream commit>-<name>` and push.
4. If `manifest.xml` changed, copy it into Excel's `wef` folder. Test on a dummy workbook.

`custom-defaults.patch` is from the older patch method and is no longer used.
