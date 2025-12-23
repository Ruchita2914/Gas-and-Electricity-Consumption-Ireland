import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



st.set_page_config(
    page_title="COVID Gas Dashboard",
    layout="wide"
)



st.markdown("""
<h2 style='text-align:center; margin-bottom:10px;'>
Gas & Electricity Consumption (Before and After COVID)
</h2>
""", unsafe_allow_html=True)



member_one = pd.read_csv(r"D:\Apdv_dashboards\gas_daily_consumption_clean_download.csv")
member_two = pd.read_json(r"D:\Apdv_dashboards\covid_gas_clean_2019_2020.json")
member_three = pd.read_csv(r"D:\Apdv_dashboards\final_APDV_aunja_dataset.csv")



member_one['day'] = pd.to_datetime(member_one['day'], errors='coerce')
member_two['date'] = pd.to_datetime(member_two['date'], errors='coerce')
member_three['Day'] = pd.to_datetime(member_three['Day'], errors='coerce')



# Sort data
member_one = member_one.sort_values('day')
member_two = member_two.sort_values('date')
member_three = member_three.sort_values('Day')


before_covid_gas = member_two[member_two['date'].dt.year <= 2020]
after_covid_gas = member_one[member_one['day'].dt.year >= 2021]


electricity_2020 = member_three[member_three['Day'].dt.year == 2020]
electricity_after = member_three[member_three['Day'].dt.year >= 2021]



scatter_before = pd.merge(
    before_covid_gas[['date', 'demand']],
    electricity_2020[['Day', 'Gas']],
    left_on="date", right_on="Day", how="inner"
)

scatter_after = pd.merge(
    after_covid_gas[['day', 'value']],
    electricity_after[['Day', 'Gas']],
    left_on="day", right_on="Day", how="inner"
)



plt.rcParams.update({
    'axes.titlesize': 10,
    'axes.labelsize': 9,
    'xtick.labelsize': 8,
    'ytick.labelsize': 8,
    'legend.fontsize': 8
})

# DASHBOARD LAYOUT

left_col, right_col = st.columns(2, gap="medium")


# LEFT COLUMN

with left_col:

    st.subheader("Daily Gas Demand (Before vs After COVID)")

    fig1, ax1 = plt.subplots(figsize=(6,3))
    ax1.plot(before_covid_gas['date'], before_covid_gas['demand'],
             label="Before COVID (2019–2020)", color="#FF69B4", alpha=0.6)
    ax1.plot(after_covid_gas['day'], after_covid_gas['value'],
             label="After COVID (2021–2023)", color="#8B0000", alpha=0.6)

    ax1.set_xlabel("Date")
    ax1.set_ylabel("Gas Demand (GWh)")
    ax1.legend()
    ax1.grid(alpha=0.3)
    st.pyplot(fig1)

    st.subheader("Customer Type Demand (Before COVID)")

    fig2, ax2 = plt.subplots(figsize=(5,2.4))
    before_covid_gas.groupby("category")["demand"].mean().sort_values().plot(
        kind="barh", ax=ax2, color="#1f77b4"
    )
    ax2.set_xlabel("Average Demand (GWh)")
    ax2.grid(alpha=0.2)
    st.pyplot(fig2)

    st.subheader("Gas Demand → Electricity Use")

    fig3, ax3 = plt.subplots(figsize=(5,2.6))
    ax3.scatter(scatter_before['demand'], scatter_before['Gas'],
                color="#FF69B4", alpha=0.45, s=20, label="Before COVID")
    ax3.scatter(scatter_after['value'], scatter_after['Gas'],
                color="#3776ab", alpha=0.45, s=20, label="After COVID")

    ax3.set_xlabel("Gas Demand (GWh)")
    ax3.set_ylabel("Electricity from Gas (MWh)")
    ax3.legend()
    ax3.grid(alpha=0.3)
    st.pyplot(fig3)


# RIGHT COLUMN

with right_col:

    st.subheader("Customer Type Demand (After COVID)")

    fig4, ax4 = plt.subplots(figsize=(5,2.4))
    after_covid_gas.groupby("customer_type")["value"].mean().sort_values().plot(
        kind="barh", ax=ax4, color="#2ca02c"
    )
    ax4.set_xlabel("Average Demand (GWh)")
    ax4.grid(alpha=0.2)
    st.pyplot(fig4)

    st.subheader("Electricity Generation (Gas vs Wind)")

    fig5, ax5 = plt.subplots(figsize=(5,2.6))
    ax5.plot(member_three['Day'], member_three['Gas'],
             label="Gas Electricity", color="#ff7f0e")
    ax5.plot(member_three['Day'], member_three['Wind'],
             label="Wind Generation", color="#1f77b4")

    ax5.set_ylabel("MWh")
    ax5.legend()
    ax5.grid(alpha=0.3)
    st.pyplot(fig5)

    st.subheader("Distribution of Daily Gas Demand")

    fig6, ax6 = plt.subplots(figsize=(5,2.4))
    ax6.hist(before_covid_gas['demand'], bins=20, alpha=0.5,
             color="#FFC300", label="Before COVID")
    ax6.hist(after_covid_gas['value'], bins=20, alpha=0.5,
             color="#008000", label="After COVID")

    ax6.set_xlabel("Gas Demand (GWh)")
    ax6.legend()
    ax6.grid(alpha=0.2)
    st.pyplot(fig6)


