import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Carbon Emissions Reporting for TME", layout="wide")

# ===== HEADER =====
st.title("Carbon Emissions Reporting for TME")
st.subheader("Travel, Meetings, and Events Analysis — EY Supply Chain Services")
st.markdown("**Dashboard by:** Your Name or Company Logo")

# ===== DATA LOAD =====
df = pd.read_csv('MOCK_DATA.csv')

# ===== SIDEBAR FILTERS =====
st.sidebar.header("Filters & Navigation")
categories = df['emission_category'].unique()
selected_categories = st.sidebar.multiselect("Select Emission Categories:", categories, default=list(categories))
df_filtered = df[df['emission_category'].isin(selected_categories)]

# ===== KPI & SUMMARY =====
st.markdown("### Key Figures")
col1, col2 = st.columns(2)
total_emissions = df_filtered['CO2_equivalent_emissions'].sum()
num_records = len(df_filtered)
col1.metric("Total CO₂e Emissions", f"{total_emissions:,.2f} kg")
col2.metric("Number of Records (Events/Trips)", num_records)

# ===== PIE CHART: EMISSIONS BY CATEGORY =====
st.markdown("### Emissions Breakdown by Category")
grouped_cat = df_filtered.groupby('emission_category')['CO2_equivalent_emissions'].sum().reset_index()
fig1, ax1 = plt.subplots()
ax1.pie(grouped_cat['CO2_equivalent_emissions'], labels=grouped_cat['emission_category'], autopct='%1.1f%%', startangle=140)
ax1.set_title('Emissions by Category')
st.pyplot(fig1)

# ===== BAR CHART: EMISSIONS BY TRAVEL MODE =====
if 'travel_mode' in df_filtered.columns and (
        df_filtered['emission_category'] == 'Travel').any():
    st.markdown("### CO₂ Emissions by Travel Mode")
    travel_df = df_filtered[df_filtered['emission_category'] == 'Travel']\
        .groupby('travel_mode')['CO2_equivalent_emissions'].sum().reset_index()
    fig2, ax2 = plt.subplots()
    sns.barplot(x='travel_mode', y='CO2_equivalent_emissions', data=travel_df, palette='Blues', ax=ax2)
    ax2.set_title('CO₂ Emissions by Travel Mode')
    ax2.set_ylabel('CO₂e Emissions (kg)')
    ax2.set_xlabel('Travel Mode')
    plt.xticks(rotation=45)
    st.pyplot(fig2)
    
# ===== TABLES: CATEGORY / TRAVEL RECS =====
st.markdown("### Emissions Details Table")
st.dataframe(grouped_cat)

if 'travel_mode' in df_filtered.columns and (
        df_filtered['emission_category'] == 'Travel').any():
    st.markdown("#### Travel Mode Details")
    st.dataframe(travel_df)

# ===== RECOMMENDATIONS & ALTERNATIVES =====
st.markdown("### Recommendations & Sustainable Alternatives")
common_alts = df_filtered.groupby('emission_category')['sustainable_alternatives'] \
    .agg(lambda x: x.mode().iat[0] if not x.mode().empty else '').reset_index()
st.table(common_alts)

# ===== ABOUT / INSTRUCTIONS =====
with st.expander("Instructions & Methodology"):
    st.write(
        """
        - This dashboard analyzes carbon emissions from synthetic TME event data (`MOCK_DATA.csv`).
        - Use the sidebar to filter by emission category.
        - Interpret charts and tables for summary, breakdown, and actionable recommendations.
        - Data Source: synthetic travel, lodging, venue, and catering carbon emissions data for project/portfolio use.
        - All calculations are sum/groupby functions; for further details, check the code or contact the owner.
        """
    )

# ===== FOOTER =====
st.markdown("---")
st.markdown("**Data Source:** MOCK_DATA.csv (synthetic event carbon emissions)")
st.markdown("For questions, contact: your_email@example.com")
