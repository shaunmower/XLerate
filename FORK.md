# About this fork

A reviewed, customised copy of [omegarhovega/XLerate](https://github.com/omegarhovega/XLerate) for Excel on Mac.
It is used with confidential workbooks, so nothing may send workbook data anywhere. This repo is public: no client details in code, presets or commits.

## Branches

- `master`: untouched copy of upstream. Never commit here.
- `custom`: upstream plus our changes. All development happens here.
- `live`: built files only. GitHub Pages serves this branch to Excel, so **a push to `live` is a release**. Ask before pushing it.

GitHub Actions must stay off: upstream's workflow would publish `master`.

## Our changes so far

- `XLerate/src/core/customDefaults.json` holds the default settings, loaded by `buildDefaultFormatSettings()`.
- General Sans and Switzer are in the task pane font list.

Put new features in new files where possible, to keep upstream merges easy. Follow the architecture rules in `CLAUDE.md`.
`XLerate/manifest.xml` keeps upstream's address and ID. `make-live.py` (on `live`) swaps in ours, so never edit those two by hand.

## Set up

In `XLerate/`: `npm ci --ignore-scripts`. Checks: `npm run ci:all`.

## Take an upstream update

1. `git fetch upstream`, then review `git diff master..upstream/master`: network calls, manifest permissions, build files, workflows and `package-lock.json`.
2. After approval, fast-forward `master`, then merge `master` into `custom`.

## Release

1. On `custom`: checks pass, then `npm run build`. Search `dist/*.js` for new network calls and web addresses.
2. In a separate worktree of `live`: copy `customDefaults.json` over `xlerate-settings.json`, then run `python3 -I make-live.py <path to XLerate/dist>`. It deletes and replaces the old built files.
3. Review the diff, commit, tag (`live-<upstream commit>-<name>`), then push after approval.
4. If `manifest.xml` changed (for example, a new ribbon button), copy it to
   `~/Library/Containers/com.microsoft.Excel/Data/Documents/wef/xlerate-manifest.xml`.
5. Restart Excel and test on a dummy workbook. GitHub's cache can take about 10 minutes to clear.

To undo a release, put the previous `live-*` tag's files back on `live`.

`live` pages have a content security policy, set in `make-live.py`, which blocks most outgoing connections. Don't loosen it without approval.

The `live` README still describes an older patch-file method (`custom-defaults.patch`). This file replaces it; update that README at the next release.
