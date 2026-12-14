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
        for image in (ROOT / "assets/images").glob("*.webp"):
            (assets / "images").mkdir(exist_ok=True)
            shutil.copy2(image, assets / "images")
        for line in (ROOT / "redirects.txt").read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            path, url = line.split()
            page = output / path
            page.parent.mkdir(parents=True, exist_ok=True)
            link = escape(url, quote=True)
            with page.open("x", encoding="utf-8") as file:
                file.write(f'<!doctype html><html lang="en"><meta charset="utf-8">'
                           f'<meta name="viewport" content="width=device-width,initial-scale=1">'
                           f'<title>Page moved · Gosia Olejniczak</title>'
                           f'<meta http-equiv="refresh" content="0;url={link}">'
                           f'<link rel="canonical" href="{link}">'
                           f'<p><a href="{link}">Continue to {link}</a></p></html>')
        (output / ".nojekyll").touch()
        if SITE.exists():
            if not (SITE / ".nojekyll").is_file():
                raise SystemExit("Existing _site is unmanaged. Preserve it before building.")
            shutil.rmtree(SITE)
        shutil.copytree(output, SITE)


if __name__ == "__main__":
    build()
