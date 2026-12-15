---
created: 2026-12-14
LLM: "OpenAI GPT-6 (Codex)"
---

# Maintaining gosiao.github.io

For a normal update, edit a page in `content/`, rebuild it, check the preview, then commit and push. **A push to `master` publishes automatically.** Saving a file, rendering or committing locally does not publish.

- [Set up another laptop](#set-up-another-laptop)
- [Build and preview](#build-and-preview)
- [Choose the file to edit](#choose-the-file-to-edit)
- [Add a publication or research project](#add-a-publication-or-research-project)
- [Add a page](#add-a-page)
- [Images and downloads](#images-and-downloads)
- [Navigation and appearance](#navigation-and-appearance)
- [Publish an update](#publish-an-update)
- [Recover an earlier version](#recover-an-earlier-version)
- [Troubleshooting](#troubleshooting)

## Set up another laptop

These commands target Bash on Linux x86-64. Use the existing Git checkout on a configured laptop. Leave the old copied website and its backups untouched. The example below uses a new directory named `academic-site`.

### 1. Check the tools

In a terminal, from any directory, run the following.

```bash
uname -sm
command -v git
command -v conda
command -v gh
```

Expect `Linux x86_64` for the installer and exact package lock below. Skip any tool already available. GitHub CLI (`gh`) is optional if you use SSH.

### 2. Install user-local tools if needed

If Conda is missing, use this pinned [Miniforge release](https://github.com/conda-forge/miniforge/releases/tag/26.9.4-2) from your home directory. It requires curl and sha256sum. The installer only runs after a successful checksum check. Use a fresh installation directory.

```bash
cd "$HOME"
installer_dir=$(mktemp -d)
curl -fL https://github.com/conda-forge/miniforge/releases/download/26.9.4-2/Miniforge3-Linux-x86_64.sh \
  -o "$installer_dir/miniforge.sh" &&
printf '%s  %s\n' bbaf16b3897da24c4be50315934ba74848f617b4495982841d6a0a60e0edbbdf \
  "$installer_dir/miniforge.sh" | sha256sum -c - &&
bash "$installer_dir/miniforge.sh" -b -p "$HOME/miniforge3"
export PATH="$HOME/miniforge3/bin:$PATH"
conda --version
```

If Git or GitHub CLI is missing, install them in a dedicated tools directory. Run from home with Conda available.

```bash
cd "$HOME"
conda create --yes --prefix "$HOME/.local/academic-tools" \
  --override-channels -c conda-forge git gh
export PATH="$HOME/.local/academic-tools/bin:$PATH"
git --version
gh --version
```

In each new terminal, repeat this line if you installed those tools here.

```bash
export PATH="$HOME/.local/academic-tools/bin:$HOME/miniforge3/bin:$PATH"
```

On macOS or Linux ARM, use the matching [Miniforge installer](https://github.com/conda-forge/miniforge#install). Use the portable environment option in step 4. Those platforms have not been tested for this site.

### 3. Clone the repository once

From home, choose a directory that does not contain another checkout.

```bash
cd "$HOME"
mkdir -p projects/websites
cd projects/websites
git clone https://github.com/gosiao/gosiao.github.com.git academic-site
cd academic-site
git status --short --branch
git remote -v
```

This public clone works without signing in. For HTTPS pushes, run the next commands inside the clone and follow the browser prompts for your GitHub account. The second command sets GitHub CLI as Git’s credential helper for GitHub on this laptop. Skip it if you already use a working helper.

```bash
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git --hostname github.com
```

Alternatively, if you have already registered an SSH key with GitHub, use SSH for this checkout.

```bash
git ls-remote git@github.com:gosiao/gosiao.github.com.git refs/heads/master
git remote set-url origin git@github.com:gosiao/gosiao.github.com.git
```

If Git has no author identity configured, set it only for this clone. Choose a verified public address or your GitHub-provided private commit address from [email settings](https://github.com/settings/emails). Both name and commit address become part of Git history.

```bash
git config --get user.name
git config --get user.email
```

If needed, run the following from the repository root.

```bash
read -r -p "Commit name: " author_name
read -r -p "Commit email: " author_email
git config --local user.name "$author_name"
git config --local user.email "$author_email"
```

### 4. Create the website environment once

**Working directory for the rest of the guide:** the repository root, where `build.py` and `content/` are located. For the new clone, use `cd "$HOME/projects/websites/academic-site"`. For an existing checkout, open its folder in a terminal and run `cd "$(git rev-parse --show-toplevel)"`.

If this checkout already contains a working `.conda-env`, skip creation and verify the versions below. On Linux x86-64, use the same locked packages as GitHub Actions.

```bash
CONDA_PKGS_DIRS="$PWD/.conda-pkgs" conda create --yes --prefix "$PWD/.conda-env" \
  --override-channels -c conda-forge --file .github/pages-linux-64.txt
```

On another supported platform, use this alternative with a recent Conda version. Use only one environment creation command per checkout.

```bash
CONDA_PKGS_DIRS="$PWD/.conda-pkgs" conda create --yes --prefix "$PWD/.conda-env" \
  --override-channels -c conda-forge --file environment.yml
```

Verify the environment.

```bash
conda run -p "$PWD/.conda-env" python --version
conda run -p "$PWD/.conda-env" quarto --version
```

The deployment uses Python 3.12 and Quarto 1.11.9. The environment and package cache are ignored by Git.

## Build and preview

Before editing, inspect your checkout.

```bash
git status --short --branch
```

If there are edits or untracked files, review and preserve them first. From a clean working tree, synchronize with production.

```bash
git switch master
git pull --ff-only origin master
```

After saving a change, build the website and start the local server.

```bash
conda run -p "$PWD/.conda-env" python build.py
conda run -p "$PWD/.conda-env" python -m http.server 48127 --bind 127.0.0.1 --directory _site
```

After the server starts, open [http://127.0.0.1:48127/](http://127.0.0.1:48127/) in your browser. Leave the server running. In another terminal at the same repository root, run the build again after each edit and refresh the browser. The existing server will then serve the updated `_site/` files.

If you see `OSError: [Errno 98] Address already in use`, a process already has port 48127 open. First try the preview link. If it is not this website, start a second server on port 48128 and open its matching link.

```bash
conda run -p "$PWD/.conda-env" python -m http.server 48128 --bind 127.0.0.1 --directory _site
```

Open [http://127.0.0.1:48128/](http://127.0.0.1:48128/). When finished, press Ctrl+C in the terminal running each server.

```bash
conda run -p "$PWD/.conda-env" python build.py
```

Stop the server with Ctrl+C. The build replaces `_site/`. Keep all original material elsewhere. Opening HTML files directly can break paths. The project’s Python build also handles comments, images, redirects and the sitemap, so direct Quarto preview is insufficient.

## Choose the file to edit

| Change | Edit |
| --- | --- |
| Introduction, About and featured research | `content/index.qmd` |
| Research overview, funding and project links | `content/research/index.qmd` |
| Publication list | `content/research/research_output.qmd` |
| Topic descriptions and selected papers | `content/research/fde.qmd`, `content/research/tda_and_qchem.qmd` |
| Paper details | `content/research/published/<paper-folder>/index.qmd` |
| Project directory | `content/projects/index.qmd` |
| Resource links, news or software | `content/links/index.qmd`, `content/news/index.qmd`, `content/software/index.qmd` |
| Research engineering, AI use or books | `content/offer/index.qmd`, `content/ai.qmd`, `content/portfolio/books/index.qmd` |
| Research ideas or Futuchem | `content/research/ideas.qmd`, `content/research/futuchem.qmd` |
| Portrait, diagrams and styles | `assets/images/` and `assets/styles.css` |
| Navigation and profile links | `design/page.html` |

Open the file with your editor, for example `nano content/index.qmd`. In nano, save with Ctrl+O, Enter and exit with Ctrl+X. Keep the two `---` delimiters and existing options such as `home: true` or `publications: true`. The template turns the title into the page heading. Use `##` for sections and `###` for subsections. A normal link looks like `[Research](/research/)`.

**Author notes.** Start each hidden line with `[//]:`. For example, the middle line below stays out of the website.

```markdown
## Selected publications

[//]: Check the publisher's pagination before updating this entry.

[All publications](/research/research_output.html)
```

Prefix every line of a multiline note. Remove the prefix to make a line visible. The raw source and Git history are public, including comments and archived files. Never commit confidential material, credentials or sensitive drafts. A page without a menu link can still appear in the sitemap.

## Add a publication or research project

### Publications

Open `content/research/research_output.qmd`. The publication list is hand-edited Markdown. There is no automatic BibTeX import. Copy an adjacent entry in the appropriate section and replace all fields with verified information. Keep a blank line between records. The following is a format example only.

```markdown
* YEAR
  *Exact published title*,
  Authors in published order.
  Journal, volume, pages or article number (YEAR).
  [Publisher](https://doi.org/DOI)
```

Keep work in preparation separate. Add preprint, data and code links only when applicable. Update selected publications on the relevant research page separately. For a dedicated paper page, use a unique folder under `content/research/published/` with an `index.qmd`. Link it from the entry using its public directory URL. Verify the [local publications page](http://127.0.0.1:48127/research/research_output.html).

### Research projects

Choose a short, permanent lowercase slug. For an example slug of `project-name`, first check that the filename is unused.

```bash
test ! -e content/research/project-name.qmd && nano content/research/project-name.qmd
```

Use the page format below. Add the project in `content/research/index.qmd` under the correct research section. To feature it under Projects, add this line with blank lines around it in `content/projects/index.qmd`.

```markdown
[Verified project title](/research/project-name.html){.topic}
```

The `.topic` style produces a linked row. Replace the example slug and title everywhere. Update the homepage separately if the research should also be featured there.

## Add a page

For a page at `/teaching/`, use the following commands only when the folder is new.

```bash
mkdir content/teaching && nano content/teaching/index.qmd
```

Use this template, replacing sample text before publishing.

```markdown
---
title: "Teaching"
description: "A short, accurate summary of the page."
---

## Section heading

Your verified content goes here.
```

Add `[Teaching](/teaching/)` to an existing page so readers can find it. A folder with `index.qmd` produces a directory URL. A standalone `content/teaching.qmd` produces `/teaching.html`. Use one layout per page. Rebuild and check [the local page](http://127.0.0.1:48127/teaching/).

If moving a page, update its incoming links and add an unused old output filename and its new destination to `redirects.txt`, for example `old-topic/index.html /research/`. The old path must be relative and end in `.html`. An active page cannot also be a redirect. The build allows site-relative destinations and the configured Substack homepage.

## Images and downloads

Keep high-resolution originals outside the checkout. Check permissions, license and photo metadata. Save a web-sized WebP file in the top level of `assets/images/` with a descriptive lowercase filename. For example, to copy an existing WebP from Downloads without replacing another file, run the following from the root.

```bash
test ! -e assets/images/diagram.webp && cp "$HOME/Downloads/diagram.webp" assets/images/
```

Reference it in a page with a caption and meaningful alternative text.

```markdown
![Figure caption](/assets/images/diagram.webp){fig-alt="Describe the information conveyed by the figure"}
```

Replace `assets/images/profile.webp` with a reviewed portrait using the same name to retain the current layout. The portrait keeps its natural proportions. Every top-level WebP in this directory is published, even if unlinked.

For downloadable papers, data or slides, use a stable, public DOI or an institutional repository link. For example, an existing dataset link is `[Research data on Zenodo](https://doi.org/10.5281/zenodo.3358788)`. For a direct download, upload the approved file to a public research repository, copy its public download URL and add a link on the corresponding page. Replace the sample URL, file type and size in this example.

```markdown
[Download slides (PDF, 2 MB)](https://example.org/slides.pdf)
```

Test the link while signed out. The current build and workflow accept no local PDFs, CSVs or notebooks. Adding a local download requires a reviewed change to both the copy rules and the workflow file-type check. Do not place files directly in `_site/`.

## Navigation and appearance

- In `design/page.html`, edit the anchors inside `<nav aria-label="Main">`. For the example page, insert `<a href="/teaching/">Teaching</a>`. Test keyboard focus and mobile wrapping.
- Edit `design/_variables.yml` to update personal links. The `profiles` keys hold the professional profile URLs; `newsletter.url` holds the Substack address; and `contact.email_alias` holds the dedicated public email alias. It is currently blank, so the email icon is omitted until you confirm a dedicated alias. Never put your primary email, credentials or other confidential information in this file.
- The contact subject is stored as the URI-encoded `contact.subject_prefix` value. It opens as `[Personal Website]` in the email subject. Keep the encoding when editing it.
- Quarto substitutes these values in Markdown and document metadata with `{{< var ... >}}`. The custom HTML template cannot evaluate those shortcodes directly, so `content/index.qmd` passes profile and contact variables through its front matter; `design/_quarto.yml` passes the newsletter URL to the shared template. Keep those references in place rather than copying the URLs into pages.
- Before enabling email contact, put only the confirmed dedicated alias in `contact.email_alias`, rebuild locally, and verify the resulting `mailto:` subject. Check generated `_site/` pages and public documents for the primary address before requesting publication. The shared profile component can later be moved to a `contact.qmd` page while retaining the same configuration variables.
- Quarto variables are not evaluated in `redirects.txt` or by the external-destination check in `build.py`. If the newsletter address changes, also update its legacy redirects in `redirects.txt` and the accepted destination in `build.py`. Those are the only separate operational references.
- In `assets/styles.css`, edit `--ink`, `--muted`, `--link` and `--rule` under `:root`. Change `--serif` for headings and the `body` font declaration for body text. The small section labels also use system fonts. Adjust `--width` and `--space` for layout. Keep visible keyboard focus and readable color contrast. Check both sides of the 650px and 850px breakpoints.
- Leave `build.py`, `design/_quarto.yml`, `.github/`, `environment.yml`, `_archive/` and `LICENSE.txt` alone during routine edits. Do not edit `.git/`, generated `_site/`, or the Conda environment. A toolchain update should change the environment specification and Linux lock together after a clean test.

## Publish an update

From the root after previewing, inspect the changes. This example publishes only the publications file. Adapt the paths and message to your edit. Include new pages and images explicitly.

```bash
git status --short --branch
git diff
git add -- content/research/research_output.qmd
git diff --cached --check
git diff --cached
```

Confirm the branch is `master` and every staged line is intended for the public repository. To unstage one file while keeping the edit, use `git restore --staged -- content/research/research_output.qmd`. Once ready, run the following.

```bash
git commit -m "Update the publication list"
git push origin master
```

A normal push to protected `master` starts [Publish academic website](https://github.com/gosiao/gosiao.github.com/actions/workflows/pages.yml). Force pushes and deletion are blocked, including for administrators. Other branches do not publish. If you prefer a review, use a new branch and merge it into master through a pull request.

Check that both build and deploy succeeded, then open [the live site](https://gosiao.github.io/) and inspect the changed page. With GitHub CLI, you can also follow the run from the root once it appears.

```bash
gh run list --workflow pages.yml --branch master --commit "$(git rev-parse HEAD)" --limit 1
```

## Recover an earlier version

Start with `git status --short --branch`. Preserve existing edits before restoring files. The following examples assume a clean, synchronized `master`.

**Examine a previous revision without changing this checkout.**

```bash
git log --oneline -15
git log --oneline -- content/index.qmd
read -r -p "Earlier commit ID: " revision
git show "${revision}:content/index.qmd"
```

For a separate copy of the complete earlier tree, use an unused sibling name.

```bash
git worktree add --detach ../academic-site-review "$revision"
```

That worktree is for inspection. Historical Jekyll revisions use a different build system. To recover one Quarto page on the current branch, first confirm the chosen file has no pending changes. Then run these commands from the original checkout.

```bash
git restore --source="$revision" -- content/index.qmd
git diff -- content/index.qmd
conda run -p "$PWD/.conda-env" python build.py
```

Preview, stage the recovered file, commit and push using the normal publication steps. History is preserved.

**Undo a published ordinary commit.** Confirm the specific commit and inspect its changes before reverting. This example is for a single non-merge commit.

```bash
git log --oneline -10
read -r -p "Commit to undo: " bad_commit
git show --stat "$bad_commit"
git revert --no-edit "$bad_commit"
conda run -p "$PWD/.conda-env" python build.py
```

After a successful preview, use `git push origin master`. If Git reports a conflict, stop and inspect `git status`. Use `git revert --abort` to cancel an in-progress revert. Avoid force pushes, history rewrites and hard resets. Reverting the original Jekyll-to-Quarto merge also requires changing the Pages publishing configuration. Treat that as a separate deployment decision.

## Troubleshooting

| Symptom | Action from the repository root |
| --- | --- |
| Conda or Quarto unavailable | Restore the PATH from setup. Check `conda run -p "$PWD/.conda-env" quarto --version`. Create the environment once if missing. |
| Conda asks for default-channel terms | Use the explicit conda-forge command in step 4. Check that you selected the correct package file for your platform. |
| Build fails | Read the first error. Check YAML quoting, both `---` boundaries, Markdown links and duplicate redirect destinations. An older preview can remain visible after a failed build. |
| Existing output is unmanaged | Inspect `_site/`. If it contains wanted files, preserve the directory under a new unused name outside the repository before rebuilding. |
| Port is busy | Open the existing preview, or use `48128` in both the server command and browser URL. Stop your preview with Ctrl+C when finished. |
| Image or page is missing | Rebuild, check exact letter case and `.html` versus directory routes, then inspect `git status --short` for untracked files. |
| Notes appear in a preview | Use `python build.py` through Conda. Prefix every hidden line with `[//]:`. Rebuild and refresh. |
| Git rejects a push | Run `git fetch origin` and `git log --oneline --left-right master...origin/master`. For diverged histories, preserve your commits and review a normal merge. Do not force-push. |
| GitHub rejects a workflow update | Check `git remote -v`. An HTTPS credential can lack workflow authorization. Use a registered SSH key for intended workflow edits. Never paste tokens into source files. |
| Site unchanged after pushing | Verify the commit on master, then check the build and deploy logs. Keep Pages set to GitHub Actions. Reload the live page after the matching run succeeds. |
