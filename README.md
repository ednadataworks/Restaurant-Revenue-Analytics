# Restaurant Revenue Analytics - Group 08

## Project files

Keep the files together in this structure:

```text
Projet_Groupe_8/
├── app.py
├── Projet_Groupe_8.code-workspace
├── requirements.txt
└── data/
    └── group_08.csv
```

## Open the project in VS Code

1. Extract the ZIP file.
2. In VS Code, choose **File > Open Folder...** and select the extracted
   `Projet_Groupe_8` folder. Alternatively, open
   `Projet_Groupe_8.code-workspace` from VS Code.
3. Open **Terminal > New Terminal**. The terminal should start in the project
   folder, beside `app.py` and `requirements.txt`.

## Run the app

In that terminal, install the dependencies and start Streamlit:

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If `.venv` already exists, skip the first command. If `python` is not
recognized, replace it in the first command with the path to your Python
executable.

macOS or Linux:

```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

The app reads `data/group_08.csv` relative to `app.py`, so it does not depend on
the folder's absolute location.

## Contribution

- Ines: Code and App (20%)
- Edna: Code and App (20%)
- Sanah: Analysis/Statistics (20%)
- Nisrine: Recommendations and Presentation (20%)
- Hiba: Recommendations and Presentation (20%)
