import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure docs directory exists
os.makedirs('docs', exist_ok=True)

# Load the data generated earlier
df = pd.read_csv('data/lotus_clinic_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.strftime('%B')

# Set style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 6))

# 1. Monthly Profit Trend (The 18% Improvement Story)
# Group by Month and calculate margin
grouped = df.groupby('Month').agg({'Profit': 'sum', 'Revenue': 'sum'})
monthly_margin = (grouped['Profit'] / grouped['Revenue']) * 100

# Adjust order based on data present
months_order = ['January', 'February', 'March'] 
available_months = [m for m in months_order if m in monthly_margin.index]
monthly_margin = monthly_margin.reindex(available_months)

plt.plot(monthly_margin.index, monthly_margin.values, marker='o', linestyle='-', color='#0078D4', linewidth=3)
plt.title('Monthly Profit Margin Growth (%)', fontsize=15)
plt.ylabel('Margin %')
plt.ylim(0, 100) # Ensure scale is clear
plt.savefig('docs/profit_trend.png')
plt.close()

# 2. Average Ticket Size by Lead Source
plt.figure(figsize=(10, 6))
avg_bill = df.groupby('Lead_Source')['Revenue'].mean().sort_values(ascending=False)
sns.barplot(x=avg_bill.index, y=avg_bill.values, palette='viridis', hue=avg_bill.index, legend=False)
plt.title('Average Ticket Size by Lead Source', fontsize=15)
plt.ylabel('Avg Revenue (₹)')
plt.savefig('docs/lead_efficiency.png')
plt.close()

print("✅ Visuals saved successfully in the /docs folder!")
