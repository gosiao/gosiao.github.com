"""Build only public material. Run with python3 build.py from the repository."""
from html import escape
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "_site"


def public_markdown(text):
    """Drop author comments before parsing Markdown, including reference links."""
    return "".join(line for line in text.splitlines(keepends=True)
                   if not line.lstrip().startswith("[//]:"))


def build():
    with tempfile.TemporaryDirectory() as work:
        project = Path(work)
        shutil.copytree(ROOT / "design", project, dirs_exist_ok=True)
        for source in (ROOT / "content").rglob("*.qmd"):
            target = project / source.relative_to(ROOT / "content")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(public_markdown(source.read_text(encoding="utf-8")), encoding="utf-8")
        subprocess.run(["quarto", "render"], cwd=project, check=True)
        output = project / "_site"
        assets = output / "assets"
        assets.mkdir(exist_ok=True)
        shutil.copy2(ROOT / "assets/styles.css", assets)
        shutil.copytree(ROOT / "assets/icons", assets / "icons", dirs_exist_ok=True)
        for image in (ROOT / "assets/images").glob("*.webp"):
            (assets / "images").mkdir(exist_ok=True)
            shutil.copy2(image, assets / "images")
        # List only content pages, never aliases, notebooks or draft sources.
        entries = []
        for html in sorted(output.rglob("*.html")):
            path = html.relative_to(output).as_posix().removesuffix("index.html")
            entries.append(f"  <url><loc>https://gosiao.github.io/{escape(path)}</loc></url>")
        (output / "sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(entries) + "\n</urlset>\n", encoding="utf-8")
        (output / "robots.txt").write_text(
            "User-agent: *\nAllow: /\nSitemap: https://gosiao.github.io/sitemap.xml\n",
            encoding="utf-8")
        for line in (ROOT / "redirects.txt").read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            path, url = line.split()
            if Path(path).is_absolute() or ".." in Path(path).parts or not path.endswith(".html"):
                raise ValueError(f"Invalid redirect file: {path}")
            local = url.startswith("/") and not url.startswith("//") and "\\" not in url
            if not local and url != "https://gosiao.substack.com/":
                raise ValueError(f"Unexpected external redirect: {url}")
            page = output / path
            page.parent.mkdir(parents=True, exist_ok=True)
            link = escape(url, quote=True)
            with page.open("x", encoding="utf-8") as file:
                file.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                           f'<meta name="viewport" content="width=device-width,initial-scale=1">'
                           f'<title>Page moved · Gosia Olejniczak</title>'
                           f'<meta http-equiv="refresh" content="0;url={link}">'
                           f'<link rel="canonical" href="{link}">'
                           f'</head><body><main><h1>Page moved</h1><p><a href="{link}">Continue to {link}</a></p></main></body></html>')
        (output / ".nojekyll").touch()
        if SITE.exists():
            if not (SITE / ".nojekyll").is_file():
                raise SystemExit("Existing _site is unmanaged. Preserve it before building.")
            shutil.rmtree(SITE)
        shutil.copytree(output, SITE)


if __name__ == "__main__":
    build()
