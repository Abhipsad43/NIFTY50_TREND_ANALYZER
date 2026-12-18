
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.express as px
from datetime import datetime

# --------------------------------
# WEBSITE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="NIFTY 50 Market Analyzer",
    page_icon="📈",
    layout="wide"
)

# --------------------------------
# COMPANY DATABASE
# --------------------------------

companies = [
    ("ADANIENT", "Adani Enterprises", "Metals & Mining"),
    ("ADANIPORTS", "Adani Ports", "Services"),
    ("APOLLOHOSP", "Apollo Hospitals", "Healthcare"),
    ("ASIANPAINT", "Asian Paints", "Consumer Durables"),
    ("AXISBANK", "Axis Bank", "Financial Services"),
    ("BAJAJ-AUTO", "Bajaj Auto", "Automobile"),
    ("BAJFINANCE", "Bajaj Finance", "Financial Services"),
    ("BAJAJFINSV", "Bajaj Finserv", "Financial Services"),
    ("BEL", "Bharat Electronics", "Capital Goods"),
    ("BHARTIARTL", "Bharti Airtel", "Telecom"),
    ("BPCL", "Bharat Petroleum", "Oil & Gas"),
    ("BRITANNIA", "Britannia Industries", "FMCG"),
    ("CIPLA", "Cipla", "Healthcare"),
    ("COALINDIA", "Coal India", "Oil & Gas"),
    ("DRREDDY", "Dr Reddys Laboratories", "Healthcare"),
    ("EICHERMOT", "Eicher Motors", "Automobile"),
    ("ETERNAL", "Eternal", "Consumer Services"),
    ("GRASIM", "Grasim Industries", "Construction Materials"),
    ("HCLTECH", "HCL Technologies", "IT"),
    ("HDFCBANK", "HDFC Bank", "Financial Services"),
    ("HDFCLIFE", "HDFC Life", "Financial Services"),
    ("HEROMOTOCO", "Hero MotoCorp", "Automobile"),
    ("HINDALCO", "Hindalco Industries", "Metals & Mining"),
    ("HINDUNILVR", "Hindustan Unilever", "FMCG"),
    ("ICICIBANK", "ICICI Bank", "Financial Services"),
    ("INDUSINDBK", "IndusInd Bank", "Financial Services"),
    ("INFY", "Infosys", "IT"),
    ("ITC", "ITC", "FMCG"),
    ("JIOFIN", "Jio Financial Services", "Financial Services"),
    ("JSWSTEEL", "JSW Steel", "Metals & Mining"),
    ("KOTAKBANK", "Kotak Mahindra Bank", "Financial Services"),
    ("LT", "Larsen & Toubro", "Construction"),
    ("M&M", "Mahindra & Mahindra", "Automobile"),
    ("MARUTI", "Maruti Suzuki", "Automobile"),
    ("MAXHEALTH", "Max Healthcare", "Healthcare"),
    ("NESTLEIND", "Nestle India", "FMCG"),
    ("NTPC", "NTPC", "Power"),
    ("ONGC", "ONGC", "Oil & Gas"),
    ("POWERGRID", "Power Grid", "Power"),
    ("RELIANCE", "Reliance Industries", "Oil & Gas"),
    ("SBILIFE", "SBI Life Insurance", "Financial Services"),
    ("SBIN", "State Bank of India", "Financial Services"),
    ("SHRIRAMFIN", "Shriram Finance", "Financial Services"),
    ("SUNPHARMA", "Sun Pharmaceutical", "Healthcare"),
    ("TATACONSUM", "Tata Consumer Products", "FMCG"),
    ("TATAMOTORS", "Tata Motors", "Automobile"),
    ("TATASTEEL", "Tata Steel", "Metals & Mining"),
    ("TCS", "Tata Consultancy Services", "IT"),
    ("TECHM", "Tech Mahindra", "IT"),
    ("WIPRO", "Wipro", "IT")
]

company_df = pd.DataFrame(
    companies,
    columns=["Symbol", "Company", "Sector"]
)

# Yahoo Finance ticker symbols
company_df["Ticker"] = company_df["Symbol"] + ".NS"


# --------------------------------
# FETCH STOCK MARKET DATA
# --------------------------------

@st.cache_data(ttl=900)
def get_market_data(period):

    records = []

    for _, company in company_df.iterrows():

        try:
            stock = yf.Ticker(company["Ticker"])

            history = stock.history(
                period=period,
                interval="1d",
                auto_adjust=False
            )

            if history.empty:
                continue

            history = history.dropna(
                subset=["Open", "Close"]
            )

            for date, row in history.iterrows():

                records.append({
                    "Date": date,
                    "Symbol": company["Symbol"],
                    "Company": company["Company"],
                    "Sector": company["Sector"],
                    "Open": row["Open"],
                    "Close": row["Close"],
                    "High": row["High"],
                    "Low": row["Low"],
                    "Volume": row["Volume"],
                    "Pct_Change": (
                        (row["Close"] - row["Open"])
                        / row["Open"]
                    ) * 100
                })

        except Exception:
            continue

    return pd.DataFrame(records)


# --------------------------------
# WEBSITE HEADER
# --------------------------------

st.title("📈 NIFTY FIFTY MARKET ANALYZER")

st.markdown(
    "### Sectoral Performance & Market Trend Dashboard"
)

st.caption(
    "Daily stock analysis | 50 Companies | 15 Sectors"
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("Dashboard Controls")

period = st.sidebar.selectbox(
    "Select Analysis Period",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
    index=3
)

if st.sidebar.button("🔄 Refresh Market Data"):
    get_market_data.clear()

    st.rerun()

st.sidebar.info(
    "Data source: Yahoo Finance. "
    "Prices are daily historical observations."
)


# --------------------------------
# LOAD DATA
# --------------------------------

with st.spinner("Fetching NIFTY 50 data..."):

    df = get_market_data(period)

if df.empty:

    st.error(
        "Market data could not be retrieved. "
        "Please refresh or try again later."
    )

    st.stop()


df["Date"] = pd.to_datetime(df["Date"]).dt.date

latest_date = df["Date"].max()

latest = df[df["Date"] == latest_date].copy()

if latest.empty:
    st.error("No latest market records available.")
    st.stop()


# --------------------------------
# MAIN SUMMARY
# --------------------------------

total_companies = latest["Symbol"].nunique()

gainers = (latest["Pct_Change"] > 0).sum()

losers = (latest["Pct_Change"] < 0).sum()

avg_change = latest["Pct_Change"].mean()

st.subheader("Market Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Companies Available", total_companies)

c2.metric("Gainers", int(gainers))

c3.metric("Losers", int(losers))

c4.metric("Average Change", f"{avg_change:.2f}%")

st.caption(
    f"Latest available trading date: {latest_date}"
)

st.divider()


# --------------------------------
# STOCK PERFORMANCE TABLE
# --------------------------------

st.subheader("🏢 NIFTY 50 Company Performance")

search = st.text_input(
    "Search company or stock symbol"
)

filtered = latest.copy()

if search:

    filtered = filtered[
        filtered["Company"].str.contains(
            search, case=False
        )
        |
        filtered["Symbol"].str.contains(
            search, case=False
        )
    ]

st.dataframe(
    filtered.sort_values(
        "Pct_Change",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)


# --------------------------------
# TOP GAINERS AND LOSERS
# --------------------------------

st.divider()

st.subheader("📊 Top Gainers and Losers")

left, right = st.columns(2)

with left:

    st.markdown("#### Top 10 Gainers")

    top_gainers = latest.nlargest(
        10, "Pct_Change"
    )

    st.dataframe(
        top_gainers[
            ["Symbol", "Company", "Pct_Change"]
        ],
        use_container_width=True,
        hide_index=True
    )

with right:

    st.markdown("#### Top 10 Losers")

    top_losers = latest.nsmallest(
        10, "Pct_Change"
    )

    st.dataframe(
        top_losers[
            ["Symbol", "Company", "Pct_Change"]
        ],
        use_container_width=True,
        hide_index=True
    )


# --------------------------------
# SECTOR ANALYSIS
# --------------------------------

st.divider()

st.subheader("🏭 Sector-Wise Performance")

sector_df = latest.groupby("Sector").agg(
    Avg_Change=("Pct_Change", "mean"),
    Total_Volume=("Volume", "sum"),
    Companies=("Symbol", "nunique")
).reset_index()

sector_df["Avg_Change"] = (
    sector_df["Avg_Change"].round(2)
)

fig_sector = px.bar(
    sector_df.sort_values("Avg_Change"),
    x="Sector",
    y="Avg_Change",
    color="Avg_Change",
    title="Average Sector Performance (%)",
    color_continuous_scale="RdYlGn"
)

st.plotly_chart(
    fig_sector,
    use_container_width=True
)

st.dataframe(
    sector_df,
    use_container_width=True,
    hide_index=True
)


# --------------------------------
# HISTORICAL STOCK TREND
# --------------------------------

st.divider()

st.subheader("📈 Historical Stock Trend")

selected_symbol = st.selectbox(
    "Choose a company",
    company_df["Symbol"].tolist()
)

stock_history = df[
    df["Symbol"] == selected_symbol
].sort_values("Date")

if not stock_history.empty:

    fig_history = px.line(
        stock_history,
        x="Date",
        y="Close",
        title=f"{selected_symbol} Closing Price Trend",
        markers=True
    )

    st.plotly_chart(
        fig_history,
        use_container_width=True
    )

else:
    st.warning("Historical data unavailable.")


# --------------------------------
# VOLUME ANALYSIS
# --------------------------------

st.divider()

st.subheader("📊 Sector Trading Volume")

fig_volume = px.bar(
    sector_df,
    x="Sector",
    y="Total_Volume",
    title="Total Trading Volume by Sector"
)

st.plotly_chart(
    fig_volume,
    use_container_width=True
)


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "NIFTY FIFTY SECTORAL PERFORMANCE "
    "AND MARKET TREND ANALYZER"
)

st.caption(
    "Educational project. Market data may be delayed, "
    "incomplete or unavailable. Not investment advice."
)

st.caption(
    f"Last website refresh: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)