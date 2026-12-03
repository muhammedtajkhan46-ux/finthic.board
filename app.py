
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# =====================================
# INVESTMENT ROBO ADVISOR APPLICATION
# =====================================

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #15345b;
}
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# PORTFOLIO ALLOCATION ENGINE
# =====================================

def calculate_risk_profile(horizon, risk_tolerance, loss_capacity):

    score = (
        horizon * 0.35
        + risk_tolerance * 0.40
        + loss_capacity * 0.25
    )

    if score <= 2:
        return "Conservative"

    elif score <= 3.5:
        return "Moderate"

    else:
        return "Aggressive"


def generate_portfolio(profile):

    portfolios = {
        "Conservative": {
            "Stocks": 20,
            "Bonds": 55,
            "Gold": 10,
            "Cash": 15
        },

        "Moderate": {
            "Stocks": 45,
            "Bonds": 35,
            "Gold": 10,
            "Cash": 10
        },

        "Aggressive": {
            "Stocks": 70,
            "Bonds": 15,
            "Gold": 10,
            "Cash": 5
        }
    }

    return portfolios[profile]


# =====================================
# INVESTMENT PROJECTION
# =====================================

def investment_projection(
    initial,
    monthly,
    years,
    annual_return
):

    monthly_rate = annual_return / 100 / 12
    months = years * 12

    balance = initial
    history = []

    for month in range(1, months + 1):

        balance = balance * (1 + monthly_rate)
        balance += monthly

        if month % 12 == 0:

            history.append({
                "Year": month // 12,
                "Portfolio Value": balance,
                "Invested Capital": initial + monthly * month
            })

    return pd.DataFrame(history)


# =====================================
# APPLICATION HEADER
# =====================================

st.title("📈 Investment Robo Advisor")

st.write(
    "An intelligent investment platform for "
    "risk assessment, portfolio optimization, "
    "investment planning and portfolio monitoring."
)

st.divider()


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Investor Profile",
        "Portfolio Allocation",
        "Investment Calculator",
        "Portfolio Rebalancing",
        "About"
    ]
)


# =====================================
# DASHBOARD
# =====================================

if page == "Dashboard":

    st.header("Investment Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Platform",
        "Robo Advisor"
    )

    col2.metric(
        "Asset Classes",
        "4"
    )

    col3.metric(
        "Portfolio Models",
        "3"
    )

    st.subheader("Investment Strategy")

    data = pd.DataFrame({
        "Asset": ["Stocks", "Bonds", "Gold", "Cash"],
        "Allocation": [45, 35, 10, 10]
    })

    fig = px.pie(
        data,
        names="Asset",
        values="Allocation",
        hole=0.45,
        title="Illustrative Moderate Portfolio"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Start by completing your investor profile "
        "to generate an illustrative portfolio."
    )


# =====================================
# INVESTOR PROFILE
# =====================================

elif page == "Investor Profile":

    st.header("Investor Risk Assessment")

    st.write(
        "Answer the following questions to identify "
        "your investment risk profile."
    )

    horizon = st.select_slider(
        "Investment horizon",
        options=[1, 2, 3, 4, 5],
        value=3,
        help="1 = Less than 1 year, 5 = More than 10 years"
    )

    risk_tolerance = st.select_slider(
        "Risk tolerance",
        options=[1, 2, 3, 4, 5],
        value=3,
        help="1 = Very low, 5 = Very high"
    )

    loss_capacity = st.select_slider(
        "Financial capacity to absorb losses",
        options=[1, 2, 3, 4, 5],
        value=3,
        help="1 = Very limited, 5 = High"
    )

    if st.button("Analyze Investor Profile"):

        profile = calculate_risk_profile(
            horizon,
            risk_tolerance,
            loss_capacity
        )

        st.session_state["profile"] = profile

        st.success(
            f"Your calculated risk category is: {profile}"
        )

        st.write("### Recommended illustrative strategy")

        if profile == "Conservative":
            st.write(
                "Focus on capital preservation and "
                "lower-volatility assets."
            )

        elif profile == "Moderate":
            st.write(
                "Balance long-term growth with "
                "risk management."
            )

        else:
            st.write(
                "Prioritize long-term growth while "
                "accepting higher market volatility."
            )


# =====================================
# PORTFOLIO ALLOCATION
# =====================================

elif page == "Portfolio Allocation":

    st.header("AI-Based Portfolio Allocation")

    profile = st.session_state.get(
        "profile",
        "Moderate"
    )

    st.write(f"Current investor profile: **{profile}**")

    portfolio = generate_portfolio(profile)

    df = pd.DataFrame({
        "Asset": list(portfolio.keys()),
        "Allocation": list(portfolio.values())
    })

    col1, col2 = st.columns([1, 1])

    with col1:

        st.subheader("Suggested Allocation")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    with col2:

        fig = px.pie(
            df,
            names="Asset",
            values="Allocation",
            hole=0.4,
            title=f"{profile} Portfolio"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.caption(
        "These are illustrative asset-class allocations, "
        "not executable investment instructions."
    )


# =====================================
# INVESTMENT CALCULATOR
# =====================================

elif page == "Investment Calculator":

    st.header("Investment Growth Calculator")

    col1, col2 = st.columns(2)

    with col1:

        initial = st.number_input(
            "Initial investment (PKR)",
            min_value=0.0,
            value=100000.0,
            step=10000.0
        )

        monthly = st.number_input(
            "Monthly investment (PKR)",
            min_value=0.0,
            value=10000.0,
            step=1000.0
        )

    with col2:

        years = st.slider(
            "Investment duration (years)",
            1,
            40,
            10
        )

        annual_return = st.slider(
            "Assumed annual return (%)",
            0.0,
            20.0,
            10.0
        )

    if st.button("Calculate Investment"):

        results = investment_projection(
            initial,
            monthly,
            years,
            annual_return
        )

        final_value = results[
            "Portfolio Value"
        ].iloc[-1]

        invested = results[
            "Invested Capital"
        ].iloc[-1]

        profit = final_value - invested

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Projected Value",
            f"PKR {final_value:,.0f}"
        )

        c2.metric(
            "Total Investment",
            f"PKR {invested:,.0f}"
        )

        c3.metric(
            "Projected Gain",
            f"PKR {profit:,.0f}"
        )

        fig = px.line(
            results,
            x="Year",
            y=["Portfolio Value", "Invested Capital"],
            title="Investment Growth Projection"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            "Projection assumes a constant monthly compounded "
            "return. Actual investment returns fluctuate, "
            "and fees, taxes and inflation are excluded."
        )


# =====================================
# PORTFOLIO REBALANCING
# =====================================

elif page == "Portfolio Rebalancing":

    st.header("Portfolio Rebalancing Tool")

    st.write(
        "Compare your actual asset allocation "
        "with your target portfolio."
    )

    profile = st.session_state.get(
        "profile",
        "Moderate"
    )

    target = generate_portfolio(profile)

    actual = {}

    for asset in target:

        actual[asset] = st.number_input(
            f"Current {asset} allocation (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(target[asset]),
            key=f"actual_{asset}"
        )

    total = sum(actual.values())

    if st.button("Analyze Portfolio"):

        if not np.isclose(total, 100, atol=0.01):

            st.error(
                f"Your allocations total {total:.2f}%. "
                "Please adjust them to equal 100%."
            )

        else:

            rebalance = []

            for asset in target:

                difference = (
                    target[asset] - actual[asset]
                )

                rebalance.append({
                    "Asset": asset,
                    "Target (%)": target[asset],
                    "Current (%)": actual[asset],
                    "Difference (%)": difference
                })

            df = pd.DataFrame(rebalance)

            st.subheader("Rebalancing Analysis")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.info(
                "Positive differences indicate an asset is "
                "below its target weight; negative differences "
                "indicate it is above its target weight."
            )


# =====================================
# ABOUT
# =====================================

elif page == "About":

    st.header("About Investment Robo Advisor")

    st.write("""
    Investment Robo Advisor is a Python-based
    educational fintech application.

    ### Main Features

    - Investor risk profiling
    - Automated portfolio allocation
    - Investment growth calculator
    - Portfolio monitoring
    - Rebalancing analysis
    - Interactive investment dashboard

    ### Technology Stack

    - Python
    - Streamlit
    - Pandas
    - NumPy
    - Plotly
    """)

    st.warning(
        "This application is an educational prototype. "
        "It does not provide regulated financial advice, "
        "execute trades, or guarantee investment returns."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Investment Robo Advisor | Educational FinTech Prototype | 2026"
)

