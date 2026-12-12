#!/usr/bin/env python3
"""Copy a reviewed XLerate build into this branch with our address, add-in ID and CSP.
Usage: python3 -I make-live.py <path to XLerate/dist>"""
import pathlib, shutil, sys

OLD_HOST, NEW_HOST = "https://omegarhovega.github.io", "https://shaunmower.github.io"
OLD_ID, NEW_ID = "e3afbfd8-06fa-47f9-a862-bdc61ed6e9bf", "f2a841eb-7ee8-4c95-97f7-aa9557750e33"
CSP = (
    "default-src 'none'; script-src 'self' https://appsforoffice.microsoft.com; "
    "style-src 'self' 'unsafe-inline' https://res-1.cdn.office.net; "
    "font-src https://res-1.cdn.office.net data:; img-src 'self' data:; "
    "connect-src 'self' https://appsforoffice.microsoft.com; "
    "base-uri 'none'; form-action 'none'"
)

def swap(text, old, new):
    if old not in text:
        sys.exit(f"Expected text not found, review the build: {old}")
    return text.replace(old, new)

dist, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(__file__).resolve().parent
for old in out.iterdir():  # remove the previous build, keep our own files
    if old.name in {".git", ".nojekyll", "LICENSE", "README.md", "make-live.py"}:
        continue
    shutil.rmtree(old) if old.is_dir() else old.unlink()
for src in dist.iterdir():
    if src.name != "index.html":  # the author's install page
        (shutil.copytree if src.is_dir() else shutil.copy)(src, out / src.name)

manifest = out / "manifest.xml"
manifest.write_text(swap(swap(manifest.read_text(), OLD_HOST, NEW_HOST), OLD_ID, NEW_ID))
for name in ("taskpane.html", "traceDialog.html"):
    page = out / name
    tag = f'<head><meta http-equiv="Content-Security-Policy" content="{CSP}"/>'
    page.write_text(swap(page.read_text(), "<head>", tag))
