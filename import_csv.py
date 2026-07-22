import os
import re
import uuid
import pandas as pd
import requests
import xml.etree.ElementTree as ET
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

CSV_FILE = os.getenv(
    "INPUT_CSV_PATH",
    "MONIGInterviews_-_all_versions_-_English_eng_-_2026-07-22-11-37-41.csv"
)
ASSET_UID = os.getenv("KOBO_ASSET_UID")
API_TOKEN = os.getenv("KOBO_API_TOKEN")
SUBMISSION_URL = os.getenv(
    "KOBO_SUBMISSION_URL",
    "https://kc.kobotoolbox.org/submission"
)

if not ASSET_UID or not API_TOKEN:
    raise ValueError("Missing KOBO_ASSET_UID or KOBO_API_TOKEN in .env file!")

headers = {
    "Authorization": f"Token {API_TOKEN}"
}

def sanitize_tag(name):
    """Sanitize string to be a strictly valid XML tag name."""
    clean = re.sub(r'[^a-zA-Z0-9_]', '_', str(name).strip())
    if clean and clean[0].isdigit():
        clean = '_' + clean
    return clean if clean else "_field"

def sanitize_text(text):
    """Remove non-printable control characters that break XML parsers."""
    if pd.isna(text) or text is None:
        return ""
    return re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', '', str(text))

print(f"Reading dataset: {CSV_FILE}...")
df = pd.read_csv(CSV_FILE, low_memory=False)
print(f"Total rows to import: {len(df)}\n")

success_count = 0
fail_count = 0

for idx, row in df.iterrows():
    root = ET.Element("data", id=ASSET_UID)
    
    # Add unique instance ID metadata
    meta = ET.SubElement(root, "meta")
    inst_id = ET.SubElement(meta, "instanceID")
    inst_id.text = f"uuid:{uuid.uuid4()}"

    # Build XML nodes matching form question names
    for col in df.columns:
        if str(col).startswith('_') or col in ['start', 'end', 'today', 'deviceid']:
            continue
            
        val_clean = sanitize_text(row[col])
        if not val_clean:
            continue
            
        tag_name = sanitize_tag(col)
        elem = ET.SubElement(root, tag_name)
        elem.text = val_clean

    xml_bytes = ET.tostring(root, encoding='utf-8', xml_declaration=True)
    files = {
        'xml_submission_file': ('submission.xml', xml_bytes, 'text/xml')
    }

    response = requests.post(SUBMISSION_URL, headers=headers, files=files)

    if response.status_code in [200, 201, 202]:
        success_count += 1
        print(f"[Row {idx + 1}/{len(df)}] Success!")
    else:
        fail_count += 1
        print(f"[Row {idx + 1}/{len(df)}] Failed ({response.status_code}): {response.text}")

print(f"\nImport Complete! Successfully imported: {success_count} | Failed: {fail_count}")
