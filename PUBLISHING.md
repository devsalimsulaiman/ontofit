# Publishing ontofit on GitHub with a Zenodo DOI

Do these in order. Zenodo must be switched on *before* you publish the GitHub release, or no DOI is made. Plan: publish the release after the main supervisor approves the paper, then put the version DOI into the paper.

## 1. Check the author details (before the release)

`CITATION.cff` and `.zenodo.json` list the five authors of the paper (Sulaiman, Che Lah, Haron, Garba, Idris). Add co-authors' ORCIDs if they have them. `repository-code` is already set to https://github.com/devsalimsulaiman/ontofit. Do this before the release: Zenodo reads `.zenodo.json` when the release is made.

## 2. Create the GitHub repository

1. On github.com: **New repository**, name `ontofit`, **Public**, no README/license (the code has them).
2. Upload the code, either:
   - **Web:** on the empty repo page click **uploading an existing file**, drag in the *contents* of this folder (not the folder itself), commit.
   - **Command line:**
     ```bash
     cd ontofit
     git init && git add -A && git commit -m "ontofit 0.1.0"
     git branch -M main
     git remote add origin https://github.com/<you>/ontofit.git
     git push -u origin main
     ```

## 3. Switch on Zenodo

1. Go to zenodo.org and **Log in with GitHub**.
2. Open your profile menu > **GitHub**. Find `ontofit` in the list and flip its switch to **On** (click **Sync now** if it is missing).

## 4. Publish a release

1. On GitHub: **Releases** > **Create a new release**, tag `v0.1.0`, title `ontofit 0.1.0`, publish.
2. Within a few minutes Zenodo shows the record and its DOI (zenodo.org > your GitHub page). Zenodo gives a *concept DOI* (always the latest version) and a *version DOI*; cite the version DOI in the paper.
3. Add the DOI badge Zenodo shows to the top of `README.md` and to `CITATION.cff` (`doi: 10.5281/zenodo.xxxxxxx`), and commit. This later commit does not need a new release.
4. Put the repository link and the **version DOI** into the paper's Data and Code Availability section and its ontofit reference.

## Later releases (for example 0.1.2)

Zenodo is already switched on, so only these steps are needed:

1. Replace the repository's files with the new version's files (the version number is already set in `pyproject.toml`, `src/ontofit/__init__.py`, `CITATION.cff` and `.zenodo.json`), commit and push. Check that the **tests** workflow on the Actions tab is green.
2. On GitHub: **Releases** > **Create a new release**, tag `v0.1.2`, title `ontofit 0.1.2`, publish.
3. Zenodo adds the new version under the same concept DOI (10.5281/zenodo.25766034) and gives it its own version DOI. Send that version DOI for the paper.

## Do not upload

The SEPON OWL file. SEPON declares no license, so it must not be redistributed. The audit fetches public files itself, and the README explains how to get the OWL from BioPortal.
