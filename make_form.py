import os
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

input_file = os.getenv(
    "INPUT_EXCEL_PATH",
    "MONIGInterviews_-_all_versions_-_English_eng_-_2026-07-22-11-37-41.xlsx"
)
output_file = os.getenv("OUTPUT_XLSFORM_PATH", "kobo_xlsform_ready.xlsx")

print(f"Reading dataset structure from '{input_file}'...")
df = pd.read_excel(input_file)

# Extract column names for XLSForm
survey_rows = []
for col in df.columns:
    if str(col).startswith('_') or col in ['start', 'end', 'today', 'deviceid']:
        continue
        
    survey_rows.append({
        'type': 'text',
        'name': str(col).strip().replace(' ', '_').replace('/', '_'),
        'label': str(col).strip()
    })

survey_df = pd.DataFrame(survey_rows)

# Export XLSForm with the mandatory 'survey' tab
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    survey_df.to_excel(writer, sheet_name='survey', index=False)

print(f"Success! Generated XLSForm schema at '{output_file}'.")
