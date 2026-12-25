import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Are late-night food delivery orders profitable?")
st.write("Business Analysis | India AI Open Round 2")

st.divider()

# 1. Business Overview
st.header("1. Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Night Orders", "29,343")
c2.metric("Night Order Share", "16.89%")
c3.metric("Night CM / Order", "₹-22.78")
c4.metric("Day CM / Order", "₹55.29")

# 2. Day vs Night Performance
st.header("2. Day vs Night Performance")

comparison = pd.DataFrame({
    "Period": ["Day", "Night"],
    "Orders": [144383, 29343],
    "AOV (₹)": [575.30, 475.08],
    "CM per Order (₹)": [55.29, -22.78],
    "Refund Rate (%)": [1.81, 2.72],
    "Cancellation Rate (%)": [2.49, 4.10]
})

period = st.selectbox(
    "Filter performance by period",
    ["Both Day and Night", "Day only", "Night only"]
)

if period == "Day only":
    filtered_comparison = comparison[
        comparison["Period"] == "Day"
    ]
elif period == "Night only":
    filtered_comparison = comparison[
        comparison["Period"] == "Night"
    ]
else:
    filtered_comparison = comparison

st.dataframe(filtered_comparison, use_container_width=True)

st.subheader("Order Comparison")
st.bar_chart(
    filtered_comparison,
    x="Period",
    y="Orders"
)

st.subheader("Contribution Margin Comparison")
st.bar_chart(
    filtered_comparison,
    x="Period",
    y="CM per Order (₹)"
)

# 3. Night Orders by Hour
st.header("3. Night Orders by Hour")

hourly = pd.DataFrame({
    "Hour": ["00:00", "01:00", "02:00", "03:00"],
    "Orders": [12281, 8796, 5303, 2963]
})

st.bar_chart(hourly, x="Hour", y="Orders")

# 4. City-wise Night Performance
st.header("4. City-wise Night Performance")

cities = pd.DataFrame({
    "City": [
        "Bengaluru",
        "Mumbai",
        "Gurugram",
        "Hyderabad"
    ],
    "Night Orders": [10070, 8973, 5239, 5061],
    "CM per Order (₹)": [-2.68, -10.43, -52.41, -53.96]
})

selected_cities = st.multiselect(
    "Filter by city",
    options=cities["City"].tolist(),
    default=cities["City"].tolist()
)

filtered_cities = cities[
    cities["City"].isin(selected_cities)
]

st.subheader("Night Orders by City")
st.bar_chart(
    filtered_cities,
    x="City",
    y="Night Orders"
)

st.subheader("Contribution Margin by City")
st.bar_chart(
    filtered_cities,
    x="City",
    y="CM per Order (₹)"
)

st.dataframe(filtered_cities, use_container_width=True)

# 5. Refund and Cancellation Analysis
st.header("5. Refund and Cancellation Analysis")

risk = pd.DataFrame({
    "Period": ["Day", "Night"],
    "Refund Rate (%)": [1.81, 2.72],
    "Cancellation Rate (%)": [2.49, 4.10]
})

st.bar_chart(
    risk,
    x="Period",
    y=["Refund Rate (%)", "Cancellation Rate (%)"]
)

st.dataframe(risk, use_container_width=True)

# 6. Free Delivery Experiment
st.header("6. Free Delivery Experiment")

a, b = st.columns(2)

a.metric("Control Orders/User", "0.6501")
b.metric("Free Delivery Orders/User", "0.7467")

st.metric("Increase in Night Orders", "+14.85%")

# 7. Key Business Findings
st.header("7. Key Business Findings")

st.markdown("""
- Night orders contribute 16.89% of delivered orders.
- Night contribution margin is negative.
- Night refund and cancellation rates are higher.
- Hyderabad has the lowest city-level night margin.
- Night repeat customer rate is 85.72%.
""")

# 8. Business Recommendations
st.header("8. Business Recommendations")

st.markdown("""
1. Optimize night-time rider costs.
2. Investigate night refunds and cancellations.
3. Improve Hyderabad night operations.
4. Review free-delivery promotions.
5. Monitor contribution margin before expanding night operations.
""")

st.success(
    "Conclusion: Night orders generate demand, "
    "but current night operations are not profitable "
    "on a contribution-margin basis."
)

st.caption(
    "Source: Zippto Night Owl project dataset. "
    "Filters apply to displayed summary data, not the full dataset. "
    "Ask-Data was tested in local demo mode, not connected to a live LLM."
)
