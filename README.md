# KoboToolbox Schema & Dataset Migrator

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey.svg)]()
[![KoboToolbox](https://img.shields.io/badge/KoboToolbox-OpenRosa%20API-green.svg)](https://www.kobotoolbox.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A Python toolkit to convert raw dataset exports into deployable KoboToolbox **XLSForm schemas** and bulk-import legacy **CSV records** through Kobo’s OpenRosa submission endpoint.

---

## ✨ Key Features

- **Auto-generated XLSForm schema**: Extracts dataset headers and builds a Kobo-compatible form with the required `survey` tab.
- **Bulk OpenRosa ingestion**: Converts CSV rows into OpenRosa XML payloads and submits them directly to KoboToolbox.
- **XML sanitization**: Removes non-printable control characters and invalid XML content to reduce `400 Bad Request` failures.
- **Secure configuration**: Uses `.env` values for tokens, asset IDs, and local file paths.
- **Cross-platform support**: Setup and usage instructions for Linux, macOS, and Windows.

---

## 📁 Repository Structure

```text
KoboToolbox/
├── .env.example          # Template for local secrets and runtime config
├── .gitignore            # Excludes secrets, virtualenvs, and local data files
├── requirements.txt      # Python dependencies
├── make_form.py          # Generates XLSForm schema from input Excel headers
├── import_csv.py         # Imports CSV rows to Kobo OpenRosa endpoint
└── README.md             # Project documentation
```

---

## ✅ Prerequisites

- Python **3.8+**
- A KoboToolbox account (Global, EU, or Humanitarian)
- A deployed Kobo form/project that matches your incoming data structure

---

## 🚀 Setup

### 1) Clone the repository

```bash
git clone https://github.com/Aman-Kasa/KoboToolbox.git
cd KoboToolbox
```

### 2) Create and activate a virtual environment

#### Linux / macOS

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

#### Windows (PowerShell)

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
```

> If activation is blocked by policy, run:
> `Set-ExecutionPolicy Unrestricted -Scope Process`

#### Windows (CMD)

```bat
python -m venv env
.\env\Scripts\activate.bat
pip install -r requirements.txt
```

---

## 🔐 Configuration

Create a local `.env` file from the template:

### Linux / macOS

```bash
cp .env.example .env
```

### Windows (PowerShell)

```powershell
Copy-Item .env.example .env
```

### Windows (CMD)

```bat
copy .env.example .env
```

Update `.env` with your values:

```env
# KoboToolbox credentials and endpoint
KOBO_API_TOKEN=your_actual_api_token_here
KOBO_ASSET_UID=your_asset_uid_here
KOBO_SUBMISSION_URL=https://kc.kobotoolbox.org/submission

# Local file paths
INPUT_EXCEL_PATH=your_dataset.xlsx
INPUT_CSV_PATH=your_dataset.csv
OUTPUT_XLSFORM_PATH=kobo_xlsform_ready.xlsx
```

---

## 🧭 Usage Workflow

### Step A: Generate XLSForm schema

```bash
# Linux / macOS
python3 make_form.py

# Windows
python make_form.py
```

This produces `kobo_xlsform_ready.xlsx` based on your source Excel headers.

### Step B: Upload and deploy in KoboToolbox

1. Open KoboToolbox dashboard.
2. Create a new project and upload `kobo_xlsform_ready.xlsx`.
3. Deploy the project.
4. Copy the **Asset UID** from the form URL and place it in `KOBO_ASSET_UID`.

### Step C: Get Kobo API token

1. Open **Account Settings** in KoboToolbox.
2. Copy your API token.
3. Paste it into `KOBO_API_TOKEN` in `.env`.

### Step D: Import CSV records

```bash
# Linux / macOS
python3 import_csv.py

# Windows
python import_csv.py
```

---

## 🔒 Security Best Practices

- Never commit `.env`, raw datasets, or generated local files containing sensitive data.
- Keep `.env.example` in version control, but keep `.env` local only.
- Rotate Kobo API tokens immediately if exposure is suspected.

---

## 🛠 Troubleshooting

- **400 Improperly Formatted XML**
  - Usually caused by invalid characters in incoming values.
  - Ensure sanitization helpers are applied before XML submission.

- **502 Bad Gateway**
  - Typically a transient Kobo endpoint/network issue.
  - Retry failed rows (preferably with logging and incremental retries).

---

## 🤝 Contributing

Contributions are welcome. Please open an issue or submit a pull request with a clear description of your proposed change.

---

## 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).
