import pandas as pd

# Load data
df = pd.read_csv('data/lotus_clinic_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.strftime('%B')

print("--- Business Analytics Report: Deep-Dive Analysis ---")

# 1. Margin per Service Category
margin_data = df.groupby('Service_Category').agg({
    'Revenue': 'sum',
    'Profit': 'sum',
    'Transaction_ID': 'count'
}).reset_index()
margin_data['Margin_Percentage'] = (margin_data['Profit'] / margin_data['Revenue']) * 100
margin_data = margin_data.sort_values('Margin_Percentage', ascending=False)

print("\n1. Margin per Service Category:")
print(margin_data[['Service_Category', 'Margin_Percentage', 'Transaction_ID']].round(2))

# 2. Tracking Retention Revenue Share
revenue_split = df.groupby('Patient_Type')['Revenue'].sum()
total_revenue = df['Revenue'].sum()
revenue_share = (revenue_split / total_revenue) * 100

print("\n2. Retention Revenue Share:")
print(revenue_share.round(2))

# 3. Monthly Profit Trend (Deep-Dive)
monthly_trend = df.groupby('Month').agg({
    'Revenue': 'sum',
    'Profit': 'sum'
}).reset_index()
# Define logical order for months
month_order = ['January', 'February', 'March', 'April']
monthly_trend['Month'] = pd.Categorical(monthly_trend['Month'], categories=month_order, ordered=True)
monthly_trend = monthly_trend.sort_values('Month')
monthly_trend['Margin_Percentage'] = (monthly_trend['Profit'] / monthly_trend['Revenue']) * 100

print("\n3. Monthly Profit Trend:")
print(monthly_trend[['Month', 'Revenue', 'Profit', 'Margin_Percentage']].round(2))

# 4. Lead Source Efficiency (Referral vs Social Media Average Bill)
source_efficiency = df.groupby('Lead_Source')['Revenue'].mean().reset_index()
source_efficiency.columns = ['Lead_Source', 'Average_Bill']

print("\n4. Lead Source Efficiency (Average Bill):")
print(source_efficiency.round(2))

# Finding comparison for README
referral_avg = source_efficiency[source_efficiency['Lead_Source'] == 'Referral']['Average_Bill'].values[0]
social_avg = source_efficiency[source_efficiency['Lead_Source'] == 'Social Media']['Average_Bill'].values[0]

print(f"\nInsight: Referral average bill is {referral_avg:.2f} vs Social Media {social_avg:.2f}.")
