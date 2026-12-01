# PULLS LINES FROM DB TO CHECK
import sqlite3

# ADD SUBOLDER scripts
from pathlib import Path
import sys
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from Repo_root import ATS_DB

from Exp_db_to_Excel import Exp_db_to_Excel

def Update():
    conn = sqlite3.connect(ATS_DB)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE ATS
        SET
            platform = CASE slug
                WHEN 'acrisureinnovation' THEN 'workday'
                WHEN 'hubspot' THEN 'greenhouse'
                WHEN 'marqeta' THEN 'ashby'
                WHEN 'plaid' THEN 'ashby'
                WHEN 'snowflakecomputing' THEN 'ashby'
            END,

            slug = CASE slug
                WHEN 'acrisureinnovation' THEN 'acrisure/wd1/Acrisure'
                WHEN 'hubspot' THEN 'hubspotjobs'
                WHEN 'marqeta' THEN 'marqeta-inc'
                WHEN 'plaid' THEN 'plaid'
                WHEN 'snowflakecomputing' THEN 'snowflake'
            END

        WHERE slug IN (
            'acrisureinnovation',
            'hubspot',
            'marqeta',
            'snowflakecomputing'
        )
    """)    

    updated = cursor.rowcount
    conn.commit()
    conn.close()

    print(f"Updated {updated} rows.")

def Query():
    with sqlite3.connect(ATS_DB) as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT *
        FROM ATS
        WHERE slug in ('acrisureinnovation',
                        'creditkarma',
                        'hubspotmarketing',
                        'hubspotstudents',
                        'hubspot',
                        'inovalon',
                        'marqeta',
                        'metlife',
                        'plaid',
                        'snowflakecomputing')
    """)

        rows = cursor.fetchall()

    for row in rows:
        print(row)

if __name__ == "__main__":
    Query()
    # Update()
