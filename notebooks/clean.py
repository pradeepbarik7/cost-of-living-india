import pandas as pd

# Load dataset
df = pd.read_csv('../cost-of-living_v2.csv')

# Filter to India only
india = df[df['country'] == 'India'].copy()

# Rename columns to meaningful names
india = india.rename(columns={
    'x1': 'meal_cheap_restaurant',
    'x2': 'meal_mid_restaurant',
    'x27': 'transport_1way',
    'x28': 'monthly_pass',
    'x35': 'utilities',
    'x37': 'internet',
    'x38': 'gym',
    'x43': 'rent_1br_city',
    'x45': 'rent_3br_city',
    'x49': 'avg_salary',
    'x51': 'crime_index',
    'x52': 'safety_index',
    'x9':  'milk_1l',
    'x11': 'rice_1kg',
    'x14': 'chicken_1kg',
})

# Keep only useful columns
cols = ['city', 'country',
        'meal_cheap_restaurant', 'meal_mid_restaurant',
        'milk_1l', 'rice_1kg', 'chicken_1kg',
        'transport_1way', 'monthly_pass', 'utilities',
        'internet', 'gym',
        'rent_1br_city', 'rent_3br_city',
        'avg_salary', 'crime_index', 'safety_index']

india = india[cols]

# Add city tier manually
tiers = {
    'Mumbai': 'Tier 1', 'Delhi': 'Tier 1', 'Bengaluru': 'Tier 1',
    'Bangalore': 'Tier 1', 'Hyderabad': 'Tier 1', 'Chennai': 'Tier 1',
    'Kolkata': 'Tier 1', 'Pune': 'Tier 2', 'Ahmedabad': 'Tier 2',
    'Jaipur': 'Tier 2', 'Surat': 'Tier 2', 'Lucknow': 'Tier 2',
    'Kochi': 'Tier 2', 'Chandigarh': 'Tier 2', 'Indore': 'Tier 2',
    'Coimbatore': 'Tier 3', 'Nagpur': 'Tier 3', 'Bhopal': 'Tier 3'
}
india['tier'] = india['city'].map(tiers).fillna('Tier 3')

# Check missing values before calculating
print("Missing values in key columns:")
print(india[['rent_1br_city', 'utilities', 'monthly_pass', 'internet', 'meal_cheap_restaurant']].isnull().sum())

# Fill missing values with column median
for col in ['rent_1br_city', 'utilities', 'monthly_pass', 'internet', 'meal_cheap_restaurant']:
    india[col] = india[col].fillna(india[col].median())

# Calculate monthly cost estimate
india['monthly_cost'] = (
    india['rent_1br_city'] +
    india['utilities'] +
    india['monthly_pass'] +
    india['internet'] +
    india['meal_cheap_restaurant'] * 30
).round(2)

# Reset index
india = india.reset_index(drop=True)

# Save cleaned file
india.to_csv('../data/india_clean.csv', index=False)

print("\nCleaned data saved!")
print("\nTop 10 cities by monthly cost:")
print(india[['city', 'tier', 'rent_1br_city', 'monthly_cost', 'avg_salary']].sort_values('monthly_cost', ascending=False).head(10).to_string())