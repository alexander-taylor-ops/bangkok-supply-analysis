import streamlit as st
import pandas as pd
import plotly.express as px

# 1. PAGE SETUP
st.set_page_config(page_title="Bangkok Market Intelligence", layout="wide")

# 2. DATA LOADING & CLEANING ENGINE
@st.cache_data
def load_bangkok_data():
    # Load your actual listings.csv
    df = pd.read_csv('listings.csv')
    
    # Basic Scrub: Drop rows missing critical info
    df = df.dropna(subset=['price', 'neighbourhood'])
    
    # Fix the Price format (string to float)
    if df['price'].dtype == 'object':
        df['price'] = df['price'].str.replace('$', '').str.replace(',', '').astype(float)

    # --- THE SAFETY FILTER (Outlier Removal) ---
    # Removes the "Ghost Data" over ฿10,000 to keep the viz readable
    df = df[df['price'] < 10000]

    # --- STRATEGIC DISTRICT MAPPING ---
    # Consolidates messy address strings into clean market categories
    def consolidate_districts(text):
        text = str(text).lower()
        if 'sukhumvit' in text or 'watthana' in text: return 'Sukhumvit'
        if 'siam' in text or 'pathum wan' in text: return 'Siam'
        if 'bang rak' in text or 'silom' in text: return 'Silom / Bang Rak'
        if 'riverside' in text or 'khlong san' in text: return 'Riverside'
        if 'nakhon' in text: return 'Old City / Phra Nakhon'
        if 'huai khwang' in text: return 'Ratchada / Huai Khwang'
        return 'Other'

    df['District'] = df['neighbourhood'].apply(consolidate_districts)
    
    # Filter out the 'Other' bucket to keep the analysis high-impact
    return df[df['District'] != 'Other']

# Initialize the data
df = load_bangkok_data()

# 3. SIDEBAR FILTERS
st.sidebar.header("Market Intelligence Filters")

# District Multi-select
selected_districts = st.sidebar.multiselect(
    "Select Strategic Districts:",
    options=sorted(df['District'].unique()),
    default=df['District'].unique()
)

# Price Range Slider (The "Senior" Analyst feature)
min_p, max_p = int(df['price'].min()), int(df['price'].max())
price_range = st.sidebar.slider(
    "Price Range (฿):",
    min_value=min_p,
    max_value=max_p,
    value=(min_p, max_p)
)

# Apply Filters
filtered_df = df[
    (df['District'].isin(selected_districts)) & 
    (df['price'] >= price_range[0]) & 
    (df['price'] <= price_range[1])
]

# 4. MAIN DASHBOARD HEADER & METRICS
st.title("🇹🇭 Bangkok Supply Intelligence")
st.markdown("---")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Strategic Units", f"{len(filtered_df):,}")
with col2:
    # Handle case where no data is selected to avoid math errors
    avg_p = filtered_df['price'].mean() if not filtered_df.empty else 0
    st.metric("Avg Market Price", f"฿{avg_p:,.0f}")
with col3:
    # Percentage of properties that are "Premium" (> ฿3,000)
    total = len(filtered_df)
    premium_count = len(filtered_df[filtered_df['price'] > 3000])
    premium_pct = (premium_count / total * 100) if total > 0 else 0
    st.metric("Luxury Tier Supply", f"{premium_pct:.1f}%")

# 5. VISUALIZATION: VOLUME VS PRICING
st.subheader("Market Positioning: Volume vs. Pricing")

if not filtered_df.empty:
    # Grouping the data for the chart (This defines 'chart_data')
    chart_data = filtered_df.groupby('District').agg({
        'price': 'mean',
        'District': 'count'
    }).rename(columns={'District': 'Listing_Count', 'price': 'Avg_Price'}).reset_index()

    # Building the Scatter Plot
    fig = px.scatter(
        chart_data, 
        x='Listing_Count', 
        y='Avg_Price', 
        size='Listing_Count',
        text='District',
        color='District',
        labels={'Listing_Count': 'Number of Properties', 'Avg_Price': 'Average Price (฿)'},
        height=600,
        template="plotly_dark",
        color_discrete_sequence=px.colors.qualitative.Prism
    )

    # Move labels and add Benchmark Line
    fig.update_traces(textposition='top center')
    
    mkt_avg = chart_data['Avg_Price'].mean()
    fig.add_hline(y=mkt_avg, line_dash="dot", 
                  annotation_text=f"Selection Avg: ฿{mkt_avg:.0f}", 
                  annotation_position="bottom right")

    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No data found for the selected filters. Please adjust your price range.")

# 6. PERFORMANCE TABLE
st.divider()
st.subheader("District Performance Detail")
st.dataframe(
    filtered_df[['District', 'room_type', 'price']].sort_values('price', ascending=False), 
    use_container_width=True, 
    hide_index=True
)
# 7. STRATEGIC INSIGHT: AVAILABILITY VS PRICE (The "Supply Gap" Analysis)
st.divider()
st.subheader("Strategic Market Gap: Price vs. Availability")

# Grouping for Availability analysis
gap_analysis = filtered_df.groupby('District').agg({
    'price': 'mean',
    'availability_30': 'mean'
}).reset_index()

# We want to show "Occupancy" (30 days - available days) because it's easier to understand
gap_analysis['Estimated_Occupancy_Rate'] = ((30 - gap_analysis['availability_30']) / 30) * 100

fig_gap = px.bar(
    gap_analysis,
    x='District',
    y='Estimated_Occupancy_Rate',
    color='price',
    labels={'Estimated_Occupancy_Rate': 'Est. Occupancy % (Next 30 Days)', 'price': 'Avg Price (฿)'},
    title="Where is the Demand? (Occupancy vs. Price)",
    template="plotly_dark",
    color_continuous_scale=px.colors.sequential.YlOrRd
)

st.plotly_chart(fig_gap, use_container_width=True)

st.info("""
**Analyst Note:** Districts with high Occupancy % and high Avg Price represent 'Supply Gaps.' 
Agoda should prioritize onboarding new inventory in these areas to capture unserved demand.
""")
# 8. EXECUTIVE SUMMARY / ANALYST NOTES
st.divider()
st.subheader("Strategic Recommendations Based On Airbnb Data")

with st.expander("Click to view Market Intelligence Summary"):
    st.markdown(f"""
    **Market Overview:** The Bangkok market is currently experiencing high demand across strategic transit-linked districts. 
    
    **Key Insights:**
    1. **Yield Leader (Sukhumvit):** Shows the strongest correlation between premium pricing and high occupancy. Recommendation: Increase 'Preferred' property recruitment here.
    2. **Supply Gap (Siam/Silom):** High occupancy rates suggest we are hitting capacity limits. New inventory in these 'Dual-Line' BTS zones will likely see immediate booking traction.
    3. **Data Integrity:** Initial analysis identified significant price outliers (฿30k+) in the Ratchada area, which were cleaned to provide a more accurate 'Competitive Set' view of the market.
    
    **Conclusion:** Focus supply acquisition on high-floor condo units in Sukhumvit and Siam to maximize Total Transaction Value (TTV).
    """)

st.success("Analysis Complete: Dashboard is ready for stakeholder review.")