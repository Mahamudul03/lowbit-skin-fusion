# Upload this repository to GitHub

Do **not** upload the ZIP file as the repository content. GitHub will store it as one compressed file and will not create the project folders.

## Browser method

1. Download `lowbit-skin-fusion-v0.2.0-github-ready.zip`.
2. Extract the ZIP on your computer.
3. Open the extracted `lowbit-skin-fusion` folder.
4. On GitHub, create a new repository named `lowbit-skin-fusion`.
5. For the cleanest setup, do not initialize the new repository with a README, `.gitignore`, or license; those files are already included here.
6. In the empty repository, select **uploading an existing file**. In an initialized repository, select **Add file → Upload files**.
7. Drag **all contents inside the extracted `lowbit-skin-fusion` folder** into GitHub's upload area. Dragging the folder itself also works in supported desktop browsers.
8. Confirm that folders such as `.github`, `configs`, `docs`, `notebooks`, `src`, and `tests` appear in the upload list.
9. Use the commit message: `Initial public research and engineering release v0.2.0`.
10. Commit directly to `main` for the first upload.

This release contains 100 files including this guide, which matches GitHub's documented maximum of 100 files in one browser upload. Every individual file is smaller than the browser's 25 MiB per-file limit.

## Most reliable method: GitHub Desktop

1. Extract the ZIP.
2. Install and sign in to GitHub Desktop.
3. Choose **File → Add local repository** and select the extracted `lowbit-skin-fusion` folder.
4. If prompted, choose **create a repository here**.
5. Commit all files with the message `Initial public research and engineering release v0.2.0`.
6. Select **Publish repository**.
7. Keep **Private** selected until author details, dataset permissions, links, and claims have been reviewed.

## Command-line method

From inside the extracted folder:

```bash
git init
git add .
git commit -m "Initial public research and engineering release v0.2.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/lowbit-skin-fusion.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Do not upload

Do not add private datasets, patient-identifying information, API keys, passwords, large model checkpoints, local virtual environments, or unreviewed clinical claims. The included `.gitignore` excludes common local artifacts, but you must still inspect the commit before publishing.

## Before making the repository public

Complete all `REPLACE_ME` fields; confirm dataset redistribution and ethics requirements; verify the CRediT statement with both authors; add ORCID identifiers only when known; rerun tests; and review `docs/PORTFOLIO_LAUNCH_CHECKLIST.md` and `docs/RELEASE_CHECKLIST.md`.
