# Running ontofit, step by step

This guide assumes no Python experience. On Windows, the quick start below sets up and opens the app with two double-clicks. Part A is for Windows with the Command Prompt (CMD). Part B covers macOS and Linux. Part C runs an audit from the command line, and Part D uses the point-and-click app (Streamlit). You only do Parts A or B once.

---

## Quick start on Windows: double-click, no typing

If you only want the point-and-click app, you don't need CMD at all.

1. **Install Python** as in step A1 below. Tick **"Add python.exe to PATH"** in the installer.
2. **Unzip ontofit** as in step A2. Right-click the zip and choose **Extract All...**, because the files won't run from inside the zip.
3. In the ontofit folder, double-click **`1_install.bat`**. A black window opens and installs everything into a private `.venv` folder. This takes a few minutes the first time. When it says **Done**, press any key to close it. You only do this once, and again after you unzip a newer version.
4. Double-click **`2_start_app.bat`** whenever you want to use the app. Your browser opens the app at http://localhost:8501. Keep the black window open while you work, and close it to stop the app.

If Windows shows **"Windows protected your PC"** the first time, click **More info**, then **Run anyway**. This appears for any downloaded .bat file. If a window says something went wrong, read its message. The Troubleshooting table at the end covers the common ones.

The rest of this guide does the same thing by typing commands, and also covers the command-line audits.

---

## Part A. One-time setup on Windows

### A1. Install Python

1. Go to https://www.python.org/downloads/ and click the yellow **Download Python 3.x** button (any 3.11 or newer works; the newest is fine).
2. Run the installer. On the first screen, **tick "Add python.exe to PATH"** at the bottom, then click **Install Now**.
3. When it finishes, open the Command Prompt: press the **Windows key**, type `cmd`, press **Enter**.
4. Check that Python works:
   ```bat
   py --version
   ```
   You should see something like `Python 3.13.1`. If you see "not recognized", restart the computer and try again; if it still fails, re-run the installer and choose **Modify** > tick **Add Python to environment variables**.

### A2. Unzip ontofit

1. Right-click `ontofit-0.1.1.zip` > **Extract All...** > choose a folder you can find again, for example `C:\Users\<you>\Documents`. (If you got ontofit from GitHub, click **Code > Download ZIP** and do the same.)
2. You now have a folder such as `C:\Users\<you>\Documents\ontofit`. It contains `README.md`, `pyproject.toml`, `src`, `refs` and so on. If extracting made a folder inside a folder (`ontofit\ontofit`), use the inner one.

### A3. Open CMD in that folder

```bat
cd /d "%USERPROFILE%\Documents\ontofit"
dir
```

`dir` should list `pyproject.toml` and `README.md`. Tip: in File Explorer you can also open the folder, click the address bar, type `cmd` and press Enter.

### A4. Create a virtual environment (a private Python just for ontofit)

```bat
py -m venv .venv
.venv\Scripts\activate
```

Your prompt now starts with `(.venv)`. **Every time you open a new CMD window**, go back to the folder (A3) and run `.venv\Scripts\activate` again before using ontofit.

### A5. Install ontofit with the app

```bat
python -m pip install --upgrade pip
pip install -e ".[gui]"
```

This takes a minute or two. Check it worked:

```bat
ontofit --help
```

You should see the commands `audit`, `compare` and `gui`.

Optional, to run the test suite: `pip install -e ".[gui,test]"` then `pytest`.

---

## Part B. One-time setup on macOS or Linux

```bash
python3 --version                      # needs 3.11 or newer; on macOS install from python.org if missing
cd ~/Documents/ontofit                 # wherever you unzipped it
python3 -m venv .venv
source .venv/bin/activate              # repeat in every new terminal
python -m pip install --upgrade pip
pip install -e ".[gui]"
ontofit --help
```

---

## Part C. Run an audit from the command line

Always: open CMD, go to the ontofit folder, activate the environment.

```bat
cd /d "%USERPROFILE%\Documents\ontofit"
.venv\Scripts\activate
```

### C1. Audit an OWL file you have on disk

The SEPON OWL file is not included (it has no license). Download it from BioPortal (https://bioportal.bioontology.org/ontologies/SEPON, **Download** on the Summary tab) and put it somewhere, e.g. `C:\Users\<you>\Downloads\SEPON.owl`. Then run (one line):

```bat
ontofit audit "%USERPROFILE%\Downloads\SEPON.owl" --refs refs\sepsis3_definition.csv refs\mimic_sepsis_variables.csv refs\ssc2026_concepts.csv --meta meta\SEPON.yaml --out results\my_SEPON_owl
```

When it finishes it prints the class count and where the report is. Open the results folder with:

```bat
start results\my_SEPON_owl
```

Inside: `report.md` (open with any text editor or VS Code), `summary.json`, `top_branches.csv`, `hollow_categories.csv`, and one `coverage_<list>.csv` per reference list (open in Excel).

Notes for CMD:
- Write the three reference files out in full as above. `refs\*.csv` does **not** work in CMD (it works on macOS/Linux).
- Put paths that contain spaces in double quotes.
- To split a long command over several lines, end each line with `^`.

### C2. Audit straight from BioPortal (needs internet)

Use the ontology's acronym instead of a file. ontofit downloads the public KG-BioPortal build and caches it in `.cache`:

```bat
ontofit audit SEPON --refs refs\sepsis3_definition.csv refs\mimic_sepsis_variables.csv refs\ssc2026_concepts.csv --meta meta\SEPON.yaml --out results\my_SEPON_kgx
```

### C3. Compare several ontologies

```bat
ontofit compare SEPON PNADO HFO STO-DRAFT --refs refs\sepsis3_definition.csv refs\mimic_sepsis_variables.csv refs\ssc2026_concepts.csv --out results\my_compare
start results\my_compare\comparison.csv
```

### C4. Reviewer workbooks and agreement

```bat
python scripts\make_review_workbook.py results\my_SEPON_owl review "Reviewer A" "Reviewer B"
python scripts\agreement.py review\SEPON_review_Reviewer_A.xlsx review\SEPON_review_Reviewer_B.xlsx disagreements.csv
```

---

## Part D. Use the point-and-click app (Streamlit)

### D1. Start it

```bat
cd /d "%USERPROFILE%\Documents\ontofit"
.venv\Scripts\activate
ontofit gui
```

Or just double-click **`2_start_app.bat`** in the ontofit folder (see the quick start at the top).

Your browser opens http://localhost:8501 by itself, showing the ontofit logo and a light blue sidebar. If it does not, open that address yourself. If Windows Firewall asks, you can click **Cancel**: the app only needs your own computer.

Keep the CMD window open while you use the app. To stop the app, click in the CMD window and press **Ctrl + C**.

(`streamlit run src\ontofit\gui.py` also starts it, if you prefer.)

### D2. Run an audit

In the sidebar on the left:

1. **Ontology.** The app audits one ontology at a time. Pick one of:
   - **BioPortal acronym** (the easiest): type the ontology's acronym, e.g. `SEPON` for the Sepsis Ontology, and press **Enter**. The app downloads its KGX files from KG-BioPortal (needs internet) and keeps a copy in `C:\Users\<you>\.cache\ontofit\kgx\<ACRONYM>`.
   - **OWL file**: upload a single OWL file (`.owl`, `.owx`, `.ofn`, `.rdf`, `.ttl`), for example the SEPON file from BioPortal. The box takes one file; to audit another, click the **x** next to the first file and upload the next one (or use `ontofit compare` from Part C).
   - **KGX files (advanced)**: upload `NAME_nodes.tsv` in the **Nodes file** box and `NAME_edges.tsv` in the **Edges file** box. BioPortal's own pages don't offer these files; they come from KG-BioPortal, and the acronym option saves them in the folder above.

   **Run audit** stays greyed out until the ontology is chosen, and a line under it says what is still missing. If a file does not fit (a nodes file in the edges box, a file that is not an ontology), a pop-up in the middle of the screen says what to change. Click **OK** to close it.
2. **Reference lists.** All five bundled lists are ticked, grouped as in the paper. Untick a list to leave it out.
   - **Primary**: Sepsis-3 with SOFA 1996, and the Surviving Sepsis Campaign 2021 guidelines. These were the current editions when SEPON was released, so they are the paper's main test.
   - **Primary and currency**: the MIMIC-Sepsis variables (ICU data), which the paper uses in both tests.
   - **Currency**: Sepsis-3 with SOFA-2 (2025), and the Surviving Sepsis Campaign 2026 guidelines, the newest editions.

   You can also upload your own CSV lists (columns `concept_id,label,synonyms,category,role,source`; separate synonyms with `|`).
3. **Advanced: metadata file (optional).** Click it to open. **Download an example file** gives a template to fill in (status, release date, contact, homepage, publication), or upload `meta\SEPON.yaml` for SEPON. The FAIR checks use it; anything left out shows as unknown, not as a failure.
4. Click **Run audit**. A large **Running the audit...** panel covers the middle of the screen while it works (a few seconds for SEPON). When it finishes, a green pop-up shows the class count and the coverage of each list; an error shows in a red pop-up instead.

The app uses the paper's words. **Present (tool)** is what the tool's lexical matching proposes, before anyone reviews it. **Suitable after review** is the share of concepts for which two reviewers found a suitable class: the paper's headline figure. For SEPON V1.0.0 with the five bundled lists, the app shows the paper's reviewed figures beside its own, in an extra column. For any other ontology there are no reviewed figures until you review the matches yourself (the verdict column of each coverage CSV).

Which file you audit changes Present (tool) a little. An **OWL file** has labels and synonyms and gives the paper's Table 4 figures (for SEPON: 21/38, 18/68, 45/78, 24/55, 21/112). The **acronym** and **KGX** options use the KGX build, which has no synonyms, and give the peer-comparison figures of Table 6 (for SEPON: 50%, 22%, 51%, 40%, 13%). The app says which one it used.

### D3. Read and download the results

- **Coverage** tab: one row per reference list with the number of concepts matched at each tier and the coverage percentage. Open a list below the table to see coverage by category, a tier chart, and the full match table; use **Show tiers** to filter (e.g. only `none` to see what is missing). **Download coverage CSV** saves that list.
- **Structure** tab: class count, depth, leaf share, orphans, hollow categories, top-level branches.
- **Metadata (FAIR)** tab: each check with its result.
- **Report** tab: the full Markdown report, with buttons to download `report.md` and `summary.json`.
- **Download all results (.zip)** at the top saves every file at once, the same files the command line writes.

Uploaded files stay on your computer. Running a new audit replaces the results on screen, so download what you need first.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `'py' is not recognized` / `'python' is not recognized` | Python is not on PATH: re-run the installer, **Modify**, tick **Add Python to environment variables**, then open a new CMD. |
| `1_install.bat` says Python was not found | Install Python from python.org with **Add python.exe to PATH** ticked, then double-click `1_install.bat` again. |
| `1_install.bat` says the file has to stay inside the ontofit folder | You opened it from inside the zip. Extract the zip first (right-click > **Extract All...**) and run it from the extracted folder. |
| `2_start_app.bat` says ontofit is not installed yet | Run `1_install.bat` first. If you moved or renamed the folder, run `1_install.bat` again. |
| The black window closes at once, or shows pip errors | Check your internet connection and run `1_install.bat` again; it reuses what is already installed. |
| `'ontofit' is not recognized` | The environment is not active. Run `.venv\Scripts\activate` in the ontofit folder. |
| `cannot be loaded because running scripts is disabled` | You are in PowerShell, not CMD. Either open CMD, or in PowerShell run `.venv\Scripts\Activate.ps1` after `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| `The GUI needs Streamlit` | Run `pip install -e ".[gui]"` with the environment active. |
| The app's reference list box is empty | Start `ontofit gui` from inside the ontofit folder, or run `ontofit gui --refs-dir "C:\path\to\ontofit\refs"`. |
| `Port 8501 is already in use` | Another app window is still running. Close it with Ctrl + C, or run `ontofit gui --port 8502`. |
| `error: argument --refs: ... refs\*.csv` or no coverage files | In CMD, list each reference CSV by name instead of using `*`. |
| "Acronym not found" | The pop-up lists the closest BioPortal acronyms; click one to fill it in, then **Run audit** again. The sepsis ontology is `SEPON`, not `SEPSIS`. |
| Acronym audit fails with a network error | Check your internet connection, or download the files and upload them instead. |
