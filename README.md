Markdown
# KoboToolbox Schema & Dataset Migrator

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey.svg)]()
[![KoboToolbox](https://img.shields.io/badge/KoboToolbox-OpenRosa%20API-green.svg)](https://www.kobotoolbox.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An automated toolset for converting raw dataset exports into deployable KoboToolbox **XLSForm schemas** and bulk-importing legacy **CSV datasets** directly into Kobo's OpenRosa submission endpoint—without exposing sensitive API keys or credentials.

---

## 🌟 Key Features

* **Auto-Generated XLSForm Schema:** Extracts dataset headers and builds a fully compatible Kobo XLSForm containing the mandatory `survey` tab.
* **Bulk OpenRosa Ingestion:** Reads dataset rows, formats them as valid OpenRosa XML payloads, and posts them straight into your active KoboToolbox database.
* **XML & Control-Byte Sanitization:** Automatically cleans non-printable control bytes (`0x00`-`0x1F`) and special symbols that break standard XML parsers (`400 Bad Request`).
* **Environment Security:** Utilizes `.env` configuration files to strictly separate private API tokens, asset UIDs, and file paths from version control.
* **Cross-Platform:** Complete setup guides for **Linux**, **Windows (PowerShell & CMD)**, and **macOS**.

---

## 📁 Repository Structure

```text
kobo-dataset-migrator/
├── .env.example          # Template for sensitive credentials (API token, Asset UID)
├── .gitignore            # Excludes venvs, cached files, local datasets, and credentials
├── requirements.txt      # Python dependencies
├── make_form.py          # Script 1: Converts raw data headers into Kobo XLSForm schema
├── import_csv.py        # Script 2: Bulk-imports CSV dataset rows into Kobo OpenRosa API
└── README.md             # Project documentation
💻 Prerequisites
Python 3.8+ installed on your system.

An active KoboToolbox account (Global / EU / Humanitarian).

🚀 Step-by-Step Setup Guide
1. Clone the Repository & Environment Setup
🐧 Linux / macOS
Bash
# Clone repository
git clone [https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git](https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git)
cd kobo-dataset-migrator

# Create virtual environment
python3 -m venv env

# Activate virtual environment
source env/bin/activate

# Install dependencies
pip install -r requirements.txt
🪟 Windows (PowerShell or Command Prompt)
PowerShell:

PowerShell
# Clone repository
git clone [https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git](https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git)
cd kobo-dataset-migrator

# Create virtual environment
python -m venv env

# Activate virtual environment
.\env\Scripts\Activate.ps1

# (If execution policy error occurs, run: Set-ExecutionPolicy Unrestricted -Scope Process)

# Install dependencies
pip install -r requirements.txt
Command Prompt (CMD):

DOS
# Clone repository
git clone [https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git](https://github.com/YOUR_USERNAME/kobo-dataset-migrator.git)
cd kobo-dataset-migrator

# Create virtual environment
python -m venv env

# Activate virtual environment
.\env\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt
2. Configure Environment Variables (.env)
Never commit private credentials or API keys to GitHub. Create your local .env configuration file from the template:

Linux / macOS:

Bash
cp .env.example .env
Windows (PowerShell):

PowerShell
Copy-Item .env.example .env
Windows (CMD):

DOS
copy .env.example .env
Open .env in a text editor (e.g., nano .env or VS Code) and update the parameters:

Code snippet
# KoboToolbox Server Details
KOBO_API_TOKEN=your_actual_api_token_here
KOBO_ASSET_UID=your_asset_uid_here
KOBO_SUBMISSION_URL=[https://kc.kobotoolbox.org/submission](https://kc.kobotoolbox.org/submission)

# Input & Output File Paths
INPUT_EXCEL_PATH=your_dataset.xlsx
INPUT_CSV_PATH=your_dataset.csv
OUTPUT_XLSFORM_PATH=kobo_xlsform_ready.xlsx
3. Workflow & Usage
Step A: Generate the Kobo XLSForm Schema
Run make_form.py to inspect your raw Excel file and produce kobo_xlsform_ready.xlsx with the mandatory survey tab:

Bash
# Linux / macOS
python3 make_form.py

# Windows
python make_form.py
Step B: Deploy Form in KoboToolbox
Go to your KoboToolbox Dashboard.

Click NEW -> Upload an XLSForm.

Select and upload the generated kobo_xlsform_ready.xlsx.

Click Create Project, then click DEPLOY.

Copy the Asset UID from your browser URL (https://kf.kobotoolbox.org/#/forms/YOUR_ASSET_UID/landing) and paste it into your .env file under KOBO_ASSET_UID.

Step C: Get Your Kobo API Token
Click your Profile Icon (top right) -> Account Settings.

Scroll to API Tokens and copy your token.

Paste it into your .env file under KOBO_API_TOKEN.

Step D: Bulk-Import CSV Data Rows
Run import_csv.py to push all dataset entries into Kobo's OpenRosa API:

Bash
# Linux / macOS
python3 import_csv.py

# Windows
python import_csv.py
🔒 Security Guidelines
To safeguard your API keys and dataset privacy:

Verify .gitignore is active: Confirm that .env, *.csv, *.xlsx, and env/ are listed so Git skips them.

Template Usage: Keep .env.example checked into Git as a reference guide for standard parameters while keeping .env strictly local.

Token Revocation: If you suspect an API key leak, regenerate your token immediately via Account Settings > API Tokens in KoboToolbox.

🛠️ Error Handling & Edge Cases
400 Improperly Formatted XML: Solved via sanitize_tag() and sanitize_text(), which strip illegal characters and non-printable control bytes prior to XML payload construction.

502 Bad Gateway: Indicates a transient server issue on KoboToolbox's endpoint. The script logs failed row indices, allowing easy targeted retries for individual rows.
