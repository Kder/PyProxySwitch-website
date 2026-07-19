# PyProxySwitch website

This directory is the static website for PyProxySwitch and is an independent
local Git repository. It intentionally has no remote.

## Structure

- Root-level HTML files are the canonical public pages.
- `documentation/*.html` contains the current versioned user documentation.
- Nested `*/index.html` files preserve URLs from the former sNews/HTTrack site
  and redirect to canonical pages.
- `css/style.css` is the shared responsive stylesheet.
- `images/` contains the project logo and legacy interface screenshots.

## Validation

Run the local link and metadata check before committing:

```powershell
D:\apps\python312\python.exe .\tools\validate_site.py
```

The validator does not make network requests. External project links should be
reviewed separately when their destinations change.
