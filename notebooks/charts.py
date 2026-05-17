import pandas as pd
import plotly.express as px

df = pd.read_csv('../data/india_clean.csv')

# Chart 1 — Monthly cost by city (top 20)
fig1 = px.bar(
    df.sort_values('monthly_cost', ascending=False).head(20),
    x='city', y='monthly_cost', color='tier',
    title='Monthly Cost of Living — Top 20 Indian Cities',
    labels={'monthly_cost': 'Monthly Cost (USD)', 'city': 'City'},
    color_discrete_map={'Tier 1': '#378ADD', 'Tier 2': '#1D9E75', 'Tier 3': '#D85A30'}
)
fig1.update_layout(xaxis_tickangle=-45)
fig1.write_html('../data/chart1.html')
fig1.show()

# Chart 2 — Rent vs Salary scatter
fig2 = px.scatter(
    df.dropna(subset=['avg_salary']),
    x='avg_salary', y='rent_1br_city',
    color='tier', hover_name='city', size='monthly_cost',
    title='Rent vs Average Salary by City',
    labels={'avg_salary': 'Avg Salary (USD/mo)', 'rent_1br_city': 'Rent 1BR (USD/mo)'},
    color_discrete_map={'Tier 1': '#378ADD', 'Tier 2': '#1D9E75', 'Tier 3': '#D85A30'}
)
fig2.write_html('../data/chart2.html')
fig2.show()

# Chart 3 — Cost breakdown for major cities
major = df[df['tier'] == 'Tier 1'].copy()
major_melted = major.melt(
    id_vars='city',
    value_vars=['rent_1br_city', 'utilities', 'monthly_pass', 'internet', 'meal_cheap_restaurant'],
    var_name='Category', value_name='Cost'
)
major_melted['Category'] = major_melted['Category'].replace({
    'rent_1br_city': 'Rent',
    'utilities': 'Utilities',
    'monthly_pass': 'Transport',
    'internet': 'Internet',
    'meal_cheap_restaurant': 'Meal (per meal)'
})
fig3 = px.bar(
    major_melted, x='city', y='Cost', color='Category',
    title='Cost Breakdown — Tier 1 Cities',
    labels={'Cost': 'Cost (USD)', 'city': 'City'},
    barmode='group'
)
fig3.write_html('../data/chart3.html')
fig3.show()

# Chart 4 — Affordability index (salary / monthly cost)
df['affordability'] = (df['avg_salary'] / df['monthly_cost']).round(2)
fig4 = px.bar(
    df.dropna(subset=['affordability']).sort_values('affordability', ascending=False).head(15),
    x='city', y='affordability', color='tier',
    title='Affordability Index — Salary vs Cost of Living (higher = better)',
    labels={'affordability': 'Affordability Score', 'city': 'City'},
    color_discrete_map={'Tier 1': '#378ADD', 'Tier 2': '#1D9E75', 'Tier 3': '#D85A30'}
)
fig4.update_layout(xaxis_tickangle=-45)
fig4.write_html('../data/chart4.html')
fig4.show()

print("All 4 charts saved!")