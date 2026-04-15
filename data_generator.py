import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

# Settings
num_records = 1200
start_date = datetime(2025, 1, 1)

data = {
    'Transaction_ID': [f'TXN_{i:04d}' for i in range(1, num_records + 1)],
    'Date': [(start_date + timedelta(days=random.randint(0, 90))).strftime('%Y-%m-%d') for _ in range(num_records)],
    'Patient_Type': [random.choice(['New', 'Follow-up']) for _ in range(num_records)],
    'Service_Category': [random.choice(['Consultation', 'Procedure', 'Pharmacy', 'Lab Test']) for _ in range(num_records)],
    'Lead_Source': [random.choice(['Social Media', 'Referral', 'Website', 'Walk-in']) for _ in range(num_records)],
    'Revenue': [random.randint(500, 15000) for _ in range(num_records)],
}

df = pd.DataFrame(data)

# Logic to simulate 18% Margin Improvement (Adding Cost column)
# High margin on Consultation, Lower on Pharmacy
def calculate_cost(row):
    if row['Service_Category'] == 'Consultation':
        return row['Revenue'] * 0.2 # 80% Margin
    elif row['Service_Category'] == 'Procedure':
        return row['Revenue'] * 0.5 # 50% Margin
    else:
        return row['Revenue'] * 0.8 # 20% Margin

df['Cost'] = df.apply(calculate_cost, axis=1)
df['Profit'] = df['Revenue'] - df['Cost']

# Exporting to CSV
df.to_csv('data/lotus_clinic_data.csv', index=False)
print("✅ Success: 1200 records generated in data/lotus_clinic_data.csv")
