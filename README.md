# Panel_sunset_v1
Solar Panel End-of-Life Explorer
Data analysis and visualisation work for the **Solar Panel End-of-Life Explorer**, built to support solar panel end-of-life (EOL) decision-making. The aim is to help QLD residents easily find the information they need to decide what to do with their solar panels.

v1.
<img width="871" height="603" alt="ver1" src="https://github.com/user-attachments/assets/17eadfef-a299-4c47-a727-33934b9ff3d0" />

v2 in progress (not included in this repo) 
<img width="3290" height="2006" alt="panel_sunset_screen_blurred" src="https://github.com/user-attachments/assets/8b1225f9-23d8-480e-8725-a6a6f7aa6709" />

## What this repository contains
A Python (Streamlit) explorer and the data work behind it.

| Path | Purpose |
|---|---|
| `app.py` | Streamlit app (initial version of the dashboard) |
| `eol.py` | End-of-life calculations |
| `ring.py` | Lifecycle ring visual |
| `data/raw`, `data/raw_csv` | Raw CER files as downloaded and as CSV |
| `data/clean` | Cleaned installation data by postcode |
| `01_clean.ipynb` | documents the analysis behind |

## Data
- **Source:** Clean Energy Regulator (CER), small-scale installation postcode data
  https://cer.gov.au/markets/reports-and-data/small-scale-installation-postcode-data 
  SGU-Solar installations by postcode, 2001 to 2010 and 2011 to present
  
  - Files in `data/raw`: *Licensed from the Clean Energy Regulator, Commonwealth of Australia under a Creative Commons Attribution 4.0 licence.*

  - Files in `data/clean` and results derived from them: *Based on Clean Energy Regulator material licensed under a Creative Commons Attribution 4.0 licence. Changes were made (cleaned and aggregated).*

## Method (summary)
- EOL year = install year + assumed lifetime (default 17 years, adjustable)
- Median install year per postcode = the year in which the cumulative installation count passes 50% of that postcode's total
- Lifetime values are assumptions, not predictions for any individual panel

## Disclosure
This is for the Data Visualization Society (DVS) mentoring program project (Oct - Dec 2026). My mentor, Mr S, reviewed and guided me throughout the process. I used Claude as a coding assistant, including ideation, drafting and app development. I directed and reviewed the outputs.
