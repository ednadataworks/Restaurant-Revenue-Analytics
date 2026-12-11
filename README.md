# Restaurant Revenue Analytics

Python · Streamlit · Pandas · Data Visualization · Business Analytics

The objective of this project is to analyze restaurant sales data (2023–2024) and turn revenue patterns into actionable decisions to help the owner increase income while gaining more free time.

The analysis covers 686 calendar days (537 active revenue-generating days, €130,577.20 total revenue, and €243.16 average revenue per active day), including a comparable period view (February 15 – December 31) to account for the partial 2023 start date.

Key findings show that Saturday is the highest-performing day on average, Tuesday records the lowest average revenue, card payments drive sales, and delivery platforms (Deliveroo, Uber Eats) have no recorded revenue—supporting practical recommendations such as considering closing on Tuesdays for more free time, prioritizing staffing on Saturdays, and exploring delivery partnerships.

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
