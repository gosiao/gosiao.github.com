# gosiao.github.io

This page is licensed under a [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/), maintained in [Quarto](https://quarto.org/), inspired by [AcademicPages](https://github.com/academicpages/academicpages.github.io) (a fork of [Minimal Mistakes](https://mademistakes.com/work/minimal-mistakes-jekyll-theme/)), and hosted on [GitHub](https://github.com/gosiao/gosiao.github.com) thanks to [GitHub Pages](https://pages.github.com/).


## Local redesign preview

From the repository root, create a local environment once and run the preview.

```sh
CONDA_PKGS_DIRS="$PWD/.conda-pkgs" conda create --override-channels -c conda-forge -p "$PWD/.conda-env" --file environment.yml
conda run -p "$PWD/.conda-env" python build.py
conda run -p "$PWD/.conda-env" python -m http.server 48127 --bind 127.0.0.1 --directory _site
```

Open http://127.0.0.1:48127/ and rebuild after editing pages in `content/`.
Always use `build.py` so lines starting with `[//]:` are omitted before rendering.
These notes remain visible in Git. Never put secrets in them.
The build replaces the generated `_site/` directory.
The shared template and configuration live in `design/`, styles in `assets/`,
and old post sources in `_archive/`. Only generated files belong in deployment.
The production branch still uses Jekyll while this redesign is under review.
