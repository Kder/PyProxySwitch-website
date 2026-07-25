# PyProxySwitch website

This directory is the static website for PyProxySwitch. It is an independent
Git repository with its own remote and is consumed by the main repository as
the `htdocs` submodule.

## Structure

- Root-level HTML files are the canonical public pages.
- `documentation/*.html` contains the current versioned user documentation.
- Nested `*/index.html` files preserve URLs from the former sNews/HTTrack site
  and redirect to canonical pages.
- `css/style.css` is the shared responsive stylesheet.
- `images/` contains the project logo and legacy interface screenshots.

## Validation

`changelog.html`, `news.html`, and current release values in other pages are
generated from the parent repository's `releases.toml`. Update them from the
parent checkout before editing or committing this submodule:

```powershell
uv run --python <system-python-3.14> python tools/sync_release_docs.py --write
uv run --python <system-python-3.14> python tools/sync_release_docs.py --check
```

Do not edit generated release sections directly. Run the local link and
metadata check before committing:

```powershell
uv run --python <system-python-3.14> python .\htdocs\tools\validate_site.py
```

The validator does not make network requests. External project links should be
reviewed separately when their destinations change.
