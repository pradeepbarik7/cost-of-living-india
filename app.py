import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="India Cost of Living", page_icon="🇮🇳", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #f8f9fa; }
    [data-testid="stSidebar"] { background-color: #ffffff; border-right: 1px solid #e0e0e0; }
    [data-testid="stMetric"] { background-color: #ffffff; border: 0.5px solid #e0e0e0; border-radius: 12px; padding: 16px; }
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
    h1 { font-weight: 500 !important; color: #1a1a1a; }
    h2, h3 { font-weight: 500 !important; color: #1a1a1a; }
</style>
""", unsafe_allow_html=True)

# Load data — no cache
df = pd.read_csv('data/india_clean.csv')

COLORS = {'Tier 1': '#378ADD', 'Tier 2': '#1D9E75', 'Tier 3': '#D85A30'}

def make_chart(data, x, y, color, title, ylabel):
    fig = px.bar(
        data.sort_values(y, ascending=False),
        x=x, y=y, color=color,
        color_discrete_map=COLORS,
        labels={y: ylabel, x: 'City', color: 'Tier'}
    )
    fig.update_layout(
        height=420, paper_bgcolor='white', plot_bgcolor='white',
        margin=dict(l=20, r=20, t=30, b=80), title=title,
        legend=dict(orientation='h', y=1.1)
    )
    fig.update_xaxes(tickangle=-40, showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    return fig

# Sidebar filters
st.sidebar.title("🇮🇳 CoL India")
st.sidebar.divider()

city_options = sorted(df['city'].tolist())
selected = st.sidebar.multiselect(
    "Select Cities",
    options=city_options,
    default=['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Pune']
)

tier_options = ['All'] + sorted(df['tier'].unique().tolist())
selected_tier = st.sidebar.selectbox("City Tier", tier_options)
st.sidebar.divider()
st.sidebar.caption("Source: Numbeo via Kaggle")

# Apply filter HERE and print for debug
if len(selected) == 0:
    selected = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Pune']

filtered = df[df['city'].isin(selected)].copy()
if selected_tier != 'All':
    filtered = filtered[filtered['tier'] == selected_tier]

# DEBUG line — remove later
st.sidebar.write(f"Showing {len(filtered)} cities")

# Main
st.title("🇮🇳 India Cost of Living Dashboard")
st.caption("Compare living costs, rent, and affordability across Indian cities")
st.divider()

# Metrics
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cities in Dataset", len(df))
c2.metric("Most Expensive", df.loc[df['monthly_cost'].idxmax(), 'city'])
c3.metric("Most Affordable", df.loc[df['monthly_cost'].idxmin(), 'city'])
c4.metric("Avg Monthly Cost", f"${df['monthly_cost'].mean():.0f}")

st.divider()

# Charts using filtered data
st.subheader("Monthly Cost of Living")
st.plotly_chart(
    make_chart(filtered, 'city', 'monthly_cost', 'tier', '', 'Monthly Cost (USD)'),
    use_container_width=True
)

st.subheader("Cost Breakdown by Category")
melted = filtered.melt(
    id_vars='city',
    value_vars=['rent_1br_city', 'utilities', 'monthly_pass', 'internet', 'meal_cheap_restaurant'],
    var_name='Category', value_name='Cost'
).replace({
    'rent_1br_city': 'Rent', 'utilities': 'Utilities',
    'monthly_pass': 'Transport', 'internet': 'Internet',
    'meal_cheap_restaurant': 'Meal'
})
fig2 = px.bar(melted, x='city', y='Cost', color='Category', barmode='group',
              labels={'Cost': 'Cost (USD)', 'city': 'City'},
              color_discrete_sequence=['#378ADD', '#1D9E75', '#D85A30', '#7F77DD', '#EF9F27'])
fig2.update_layout(height=420, paper_bgcolor='white', plot_bgcolor='white',
                   margin=dict(l=20, r=20, t=30, b=80),
                   legend=dict(orientation='h', y=1.1))
fig2.update_xaxes(tickangle=-40, showgrid=False)
fig2.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Affordability Index")
aff = filtered.dropna(subset=['avg_salary']).copy()
aff['affordability'] = (aff['avg_salary'] / aff['monthly_cost']).round(2)
st.plotly_chart(
    make_chart(aff, 'city', 'affordability', 'tier', '', 'Affordability Score'),
    use_container_width=True
)

st.divider()

# Salary Optimizer
st.subheader("💰 Salary Optimizer")
col1, col2 = st.columns(2)
with col1:
    salary = st.number_input("Annual Salary (USD)", min_value=1000, max_value=500000, value=20000, step=1000)
    city_choice = st.selectbox("City", sorted(df['city'].tolist()))
with col2:
    row = df[df['city'] == city_choice].iloc[0]
    monthly = salary / 12
    cost = row['monthly_cost']
    surplus = monthly - cost
    st.metric("Monthly Salary", f"${monthly:,.0f}")
    st.metric("Monthly Cost", f"${cost:,.0f}")
    if surplus > 0:
        st.metric("Surplus", f"${surplus:,.0f}", delta="Comfortable ✓")
    else:
        st.metric("Surplus", f"${surplus:,.0f}", delta="Tight budget", delta_color="inverse")

st.divider()

# Insights
st.subheader("💡 Key Insights")
a, b, c = st.columns(3)
a.info("🏙️ Mumbai rent is **2.2× higher** than Jaipur")
b.success("📈 Hyderabad has the **best salary-to-cost ratio**")
c.warning("💸 Tier-2 cities cost **38% less** than Tier-1")