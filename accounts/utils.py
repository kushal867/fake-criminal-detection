import pandas as pd
from django.conf import settings
import os

def check_criminal_record(name, phone, nagrita, address):
    excel_path = os.path.join(settings.BASE_DIR, 'criminal_records.xlsx')
    if not os.path.exists(excel_path):
        return False
    
    df = pd.read_excel(excel_path)
    
    # Simple check: if any of the fields match exactly
    # In a real AI agent, we might use fuzzy matching or more complex logic
    # Here we check if the combination or individual critical fields match
    
    match = df[
        (df['Nagrita'].astype(str) == str(nagrita)) | 
        (df['Phone'].astype(str) == str(phone)) |
        ((df['Name'].str.lower() == name.lower()) & (df['Address'].str.lower() == address.lower()))
    ]
    
    return not match.empty
