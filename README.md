---
created: 2026-12-14
LLM: "OpenAI GPT-6 (Codex)"
---

# Gosia Olejniczak’s academic website

This repository contains data about my projects and initiatives, and is rendered to a static website at [https://gosiao.github.io](https://gosiao.github.io/) via GitHub Pages. The content is written by me; the pages are generated with AI assistance.

**Updating the site?** Start with the [maintenance guide](AI_maintenance_guide.md). A push to `master` starts a public deployment.

## Structure

| Location | Purpose |
| --- | --- |
| `content/` | Editable Quarto Markdown pages, starting with `index.qmd` |
| `design/` | Shared HTML template, navigation, Quarto settings and `_variables.yml` personal links |
| `assets/` | CSS and WebP images |
| `build.py`, `redirects.txt` | Filter author notes, render pages, add assets, sitemap and redirects |
| `environment.yml`, `.github/pages-linux-64.txt` | Environment specification and exact Linux build packages |
| `.github/workflows/pages.yml` | GitHub Pages build and deployment |
| `_archive/` | Historical posts and supporting material excluded from the site |
| `_site/` | Disposable local output, ignored by Git |

## Build and preview

From the repository root on Linux x86-64 with Conda, create the environment once.

```bash
CONDA_PKGS_DIRS="$PWD/.conda-pkgs" conda create --yes --prefix "$PWD/.conda-env" \
  --override-channels -c conda-forge --file .github/pages-linux-64.txt
```

Build with Python 3.12 and Quarto 1.11.9, then open [the local preview](http://127.0.0.1:48127/).

```bash
conda run -p "$PWD/.conda-env" python build.py
conda run -p "$PWD/.conda-env" python -m http.server 48127 --bind 127.0.0.1 --directory _site
```

If the server reports `Address already in use`, a preview is already using that port. Open the link above. If it does not show this site, choose another port, such as `48128`, in both the command and browser address. Keep the server running while you preview. Press Ctrl+C in its terminal when you are finished.

After the server starts, open [http://127.0.0.1:48127/](http://127.0.0.1:48127/) in your browser.

Use `build.py` for every render. It omits lines beginning with `[//]:` before Quarto processes them. **Notes are still public in this repository.** Keep confidential information outside Git.

## Deployment

[GitHub Actions](https://github.com/gosiao/gosiao.github.com/actions/workflows/pages.yml) builds pushes to `master` and publishes only the checked contents of `_site/` via the `github-pages` environment. The website uses static HTML, CSS and local images. No backend is required.

## License

The website content is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE.txt](LICENSE.txt) for the full license text. Third-party materials remain subject to their own license and attribution terms.
