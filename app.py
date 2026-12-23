
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ---------------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------------
st.set_page_config(
    page_title="NIFTY 50 | Market Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# PREMIUM DARK THEME
# ---------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #08111f;
    --panel: #101d30;
    --panel2: #13243a;
    --line: rgba(148,163,184,.16);
    --muted: #91a3b9;
    --white: #eef5ff;
    --green: #19d3a2;
    --red: #ff647c;
    --blue: #63a8ff;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background:
      radial-gradient(circle at 82% 0%, rgba(40,104,160,.16), transparent 28%),
      linear-gradient(135deg, #07101d 0%, #0a1525 55%, #08111f 100%);
    color: var(--white);
}
[data-testid="stHeader"] { background: rgba(8,17,31,.85); }
[data-testid="stSidebar"] {
    background: #0b1727;
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] * { color: #eaf2ff; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1500px; }
h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; color: var(--white) !important; }
p, label, .stCaption { color: var(--muted); }
.hero {
    padding: 28px 30px;
    border: 1px solid rgba(99,168,255,.22);
    border-radius: 22px;
    background: linear-gradient(115deg, rgba(21,49,78,.96), rgba(13,29,48,.88));
    box-shadow: 0 18px 55px rgba(0,0,0,.22);
    margin-bottom: 22px;
}
.eyebrow {
    color: var(--green); font-size: 11px; font-weight: 700;
    letter-spacing: 2px; text-transform: uppercase; margin-bottom: 8px;
}
.hero-title { font: 700 32px 'Space Grotesk',sans-serif; color: #f3f8ff; margin: 0; }
.hero-sub { color: #a9bbd1; margin-top: 8px; font-size: 14px; }
.pill {
    display:inline-block; border:1px solid rgba(25,211,162,.3);
    background:rgba(25,211,162,.09); color:#52e6bf;
    padding:7px 12px; border-radius:30px; font-size:11px; font-weight:700;
}
.metric-card {
    background: linear-gradient(145deg, #14263d, #0e1b2d);
    border: 1px solid var(--line); border-radius: 17px;
    padding: 18px 19px; min-height: 122px;
    box-shadow: 0 10px 30px rgba(0,0,0,.13);
}
.metric-label { color:#9fb0c5; font-size:12px; font-weight:600; }
.metric-value { color:#f3f8ff; font:700 28px 'Space Grotesk',sans-serif; margin-top:9px; }
.metric-note { color:#8fa4bb; font-size:11px; margin-top:4px; }
.section-kicker {
    color:#62a9ff; text-transform:uppercase; letter-spacing:1.6px;
    font-size:10px; font-weight:700; margin-bottom:4px;
}
.panel {
    background: rgba(16,29,48,.88);
    border:1px solid var(--line); border-radius:18px;
    padding:18px 20px; margin-bottom:16px;
}
div[data-testid="stDataFrame"] {
    border:1px solid var(--line); border-radius:12px; overflow:hidden;
}
.stButton button {
    background: linear-gradient(90deg,#087f68,#10b98d);
    color:white; border:0; border-radius:10px; font-weight:700;
}
.stButton button:hover { border:1px solid #54e7c0; color:white; }
.stSelectbox div[data-baseweb="select"] > div,
.stTextInput input, .stMultiSelect div[data-baseweb="select"] > div {
    background:#122239; border-color:#2a405b; color:#eef5ff;
}
hr { border-color: var(--line); }
footer { visibility:hidden; }
#MainMenu { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# COMPANY DATABASE - same 50-company list as original app
# ---------------------------------------------------------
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
company_df = pd.DataFrame(companies, columns=["Symbol", "Company", "Sector"])
company_df["Ticker"] = company_df["Symbol"] + ".NS"

# ---------------------------------------------------------
# DATA FETCH - retained from the original application
# ---------------------------------------------------------
@st.cache_data(ttl=900, show_spinner=False)
def get_market_data(period):
    records = []
    for _, company in company_df.iterrows():
        try:
            history = yf.Ticker(company["Ticker"]).history(
                period=period, interval="1d", auto_adjust=False
            )
            if history.empty:
                continue
            history = history.dropna(subset=["Open", "Close"])
            for date, row in history.iterrows():
                if row["Open"] == 0:
                    continue
                records.append({
                    "Date": date,
                    "Symbol": company["Symbol"],
                    "Company": company["Company"],
                    "Sector": company["Sector"],
                    "Open": float(row["Open"]),
                    "Close": float(row["Close"]),
                    "High": float(row["High"]),
                    "Low": float(row["Low"]),
                    "Volume": int(row["Volume"]),
                    "Pct_Change": ((row["Close"] - row["Open"]) / row["Open"]) * 100
                })
        except Exception:
            continue
    return pd.DataFrame(records)

# ---------------------------------------------------------
# SIDEBAR CONTROLS
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 📊 NIFTY 50")
    st.caption("MARKET INTELLIGENCE")
    st.markdown("---")
    period_label = st.selectbox(
        "Historical period",
        ["1 month", "3 months", "6 months", "1 year", "2 years", "5 years"],
        index=3
    )
    period_map = {
        "1 month": "1mo", "3 months": "3mo", "6 months": "6mo",
        "1 year": "1y", "2 years": "2y", "5 years": "5y"
    }
    period = period_map[period_label]
    st.markdown("---")
    if st.button("↻  Refresh market data", use_container_width=True):
        get_market_data.clear()
        st.rerun()
    st.markdown("---")
    st.caption("DATA SOURCE")
    st.info("Yahoo Finance · Daily historical observations. Data may be delayed or incomplete.")
    st.caption("Updated when this dashboard refreshes. Cache duration: 15 minutes.")

# ---------------------------------------------------------
# LOAD AND PREPARE DATA
# ---------------------------------------------------------
with st.spinner("Loading market data for the 50 companies..."):
    df = get_market_data(period)

if df.empty:
    st.error("Market data could not be retrieved. Please refresh or try again later.")
    st.stop()

df["Date"] = pd.to_datetime(df["Date"]).dt.date
latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date].copy()

if latest.empty:
    st.warning("No latest market records are available.")
    st.stop()

# ---------------------------------------------------------
# HERO HEADER
# ---------------------------------------------------------
st.markdown(f"""
<div class="hero">
  <div class="eyebrow">MARKET INTELLIGENCE • INDIA</div>
  <div class="hero-title">NIFTY 50 <span style="color:#19d3a2">ANALYTICS</span></div>
  <div class="hero-sub">Sector performance, stock movements and historical market trends — in one place.</div>
  <div style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap">
    <span class="pill">● DAILY MARKET DATA</span>
    <span class="pill">49 TICKERS IN CURRENT LIST</span>
    <span class="pill">15 SECTORS IN PROJECT DATA</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# FILTERS
# ---------------------------------------------------------
f1, f2 = st.columns([1, 2])
with f1:
    sector_options = ["All sectors"] + sorted(latest["Sector"].dropna().unique().tolist())
    chosen_sector = st.selectbox("Filter by sector", sector_options)
with f2:
    search = st.text_input("Search a company or symbol", placeholder="e.g. Reliance, INFY, HDFCBANK")

filtered = latest.copy()
if chosen_sector != "All sectors":
    filtered = filtered[filtered["Sector"] == chosen_sector]
if search.strip():
    mask = (
        filtered["Company"].str.contains(search, case=False, na=False) |
        filtered["Symbol"].str.contains(search, case=False, na=False)
    )
    filtered = filtered[mask]

# ---------------------------------------------------------
# MARKET SUMMARY CARDS
# ---------------------------------------------------------
total_companies = latest["Symbol"].nunique()
gainers = int((latest["Pct_Change"] > 0).sum())
losers = int((latest["Pct_Change"] < 0).sum())
unchanged = int((latest["Pct_Change"] == 0).sum())
avg_change = latest["Pct_Change"].mean()
market_tone = "Positive breadth" if gainers > losers else "Negative breadth" if losers > gainers else "Balanced breadth"

metrics = [
    ("COMPANIES AVAILABLE", f"{total_companies}/50", "Stocks with available data"),
    ("GAINERS", str(gainers), "Positive open-to-close change"),
    ("LOSERS", str(losers), "Negative open-to-close change"),
    ("AVERAGE CHANGE", f"{avg_change:+.2f}%", market_tone)
]
cols = st.columns(4)
for col, (label, value, note) in zip(cols, metrics):
    col.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True
    )

st.caption(f"Latest available trading date: **{latest_date}**  ·  Unchanged: {unchanged}")
st.markdown("---")

# ---------------------------------------------------------
# MARKET MOVERS AND SECTOR PERFORMANCE
# ---------------------------------------------------------
st.markdown('<div class="section-kicker">MARKET PULSE</div>', unsafe_allow_html=True)
st.subheader("Today's market snapshot")

left, right = st.columns([1.15, 1])
with left:
    movers = pd.concat([
        latest.nlargest(5, "Pct_Change"),
        latest.nsmallest(5, "Pct_Change")
    ]).drop_duplicates("Symbol").sort_values("Pct_Change")
    movers["Direction"] = movers["Pct_Change"].apply(lambda x: "Gainer" if x >= 0 else "Loser")
    fig_movers = px.bar(
        movers, x="Pct_Change", y="Symbol", orientation="h",
        color="Direction", color_discrete_map={"Gainer": "#19d3a2", "Loser": "#ff647c"},
        hover_data=["Company", "Close"], text=movers["Pct_Change"].map(lambda x: f"{x:+.2f}%")
    )
    fig_movers.update_layout(
        template="plotly_dark", title="Top movers · % change",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=390, margin=dict(l=10,r=10,t=55,b=20),
        legend_title_text="", xaxis_title="Change (%)", yaxis_title=""
    )
    fig_movers.update_traces(textposition="outside", cliponaxis=False)
    st.plotly_chart(fig_movers, use_container_width=True)

with right:
    sector_df = latest.groupby("Sector").agg(
        Avg_Change=("Pct_Change", "mean"),
        Total_Volume=("Volume", "sum"),
        Companies=("Symbol", "nunique")
    ).reset_index()
    sector_df["Avg_Change"] = sector_df["Avg_Change"].round(2)
    fig_sector = px.bar(
        sector_df.sort_values("Avg_Change"),
        x="Avg_Change", y="Sector", orientation="h",
        color="Avg_Change",
        color_continuous_scale=["#ff647c", "#20334b", "#19d3a2"],
        color_continuous_midpoint=0,
        hover_data=["Companies", "Total_Volume"],
        title="Sector performance · average change"
    )
    fig_sector.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", height=390,
        margin=dict(l=10,r=10,t=55,b=20),
        coloraxis_showscale=False, xaxis_title="Average change (%)", yaxis_title=""
    )
    st.plotly_chart(fig_sector, use_container_width=True)

# ---------------------------------------------------------
# STOCK HEATMAP
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-kicker">VISUAL MARKET MAP</div>', unsafe_allow_html=True)
st.subheader("NIFTY 50 stock heatmap")
st.caption("Each tile represents a company. Tile size reflects trading volume; colour reflects open-to-close percentage change.")
heatmap = latest[latest["Volume"] > 0].copy()
if not heatmap.empty:
    fig_heat = px.treemap(
        heatmap, path=["Sector", "Symbol"], values="Volume",
        color="Pct_Change",
        color_continuous_scale=["#ff647c", "#172b43", "#19d3a2"],
        color_continuous_midpoint=0,
        hover_data={"Company": True, "Pct_Change": ":.2f", "Volume": ":,"}
    )
    fig_heat.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=5,r=5,t=10,b=5), height=470,
        coloraxis_colorbar_title="% change"
    )
    st.plotly_chart(fig_heat, use_container_width=True)

# ---------------------------------------------------------
# COMPANY TABLE
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-kicker">COMPANY SCREENER</div>', unsafe_allow_html=True)
st.subheader("NIFTY 50 company performance")
table_cols = ["Symbol", "Company", "Sector", "Open", "Close", "High", "Low", "Pct_Change", "Volume"]
display_df = filtered[table_cols].sort_values("Pct_Change", ascending=False).copy()
st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Open": st.column_config.NumberColumn("Open (₹)", format="₹%.2f"),
        "Close": st.column_config.NumberColumn("Close (₹)", format="₹%.2f"),
        "High": st.column_config.NumberColumn("High (₹)", format="₹%.2f"),
        "Low": st.column_config.NumberColumn("Low (₹)", format="₹%.2f"),
        "Pct_Change": st.column_config.NumberColumn("Change (%)", format="%.2f%%"),
        "Volume": st.column_config.NumberColumn("Volume", format="%d")
    }
)
st.caption(f"Showing {len(display_df)} of {total_companies} companies with available data.")

# ---------------------------------------------------------
# HISTORICAL PRICE TREND
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-kicker">HISTORICAL ANALYSIS</div>', unsafe_allow_html=True)
st.subheader("Explore an individual stock")
h1, h2 = st.columns([1, 2])
with h1:
    selected_symbol = st.selectbox("Choose a company", company_df["Symbol"].tolist())
    selected_metric = st.radio("Chart metric", ["Closing price", "Trading volume"], horizontal=False)
stock_history = df[df["Symbol"] == selected_symbol].sort_values("Date").copy()

if not stock_history.empty:
    y_col = "Close" if selected_metric == "Closing price" else "Volume"
    fig_history = px.line(
        stock_history, x="Date", y=y_col,
        title=f"{selected_symbol} · {selected_metric}",
        markers=False
    )
    fig_history.update_traces(line=dict(color="#19d3a2", width=2.5), fill="tozeroy",
                              fillcolor="rgba(25,211,162,.08)")
    fig_history.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", height=380,
        margin=dict(l=10,r=10,t=55,b=20),
        xaxis_title="", yaxis_title="₹" if y_col == "Close" else "Shares"
    )
    with h2:
        st.plotly_chart(fig_history, use_container_width=True)
else:
    st.warning("Historical data is unavailable for this company in the selected period.")

# ---------------------------------------------------------
# SECTOR DETAILS + VOLUME
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-kicker">SECTOR INTELLIGENCE</div>', unsafe_allow_html=True)
st.subheader("Sector breakdown")
s1, s2 = st.columns([1, 1])
with s1:
    sector_table = sector_df.sort_values("Avg_Change", ascending=False).copy()
    st.dataframe(
        sector_table,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Avg_Change": st.column_config.NumberColumn("Average change (%)", format="%.2f%%"),
            "Total_Volume": st.column_config.NumberColumn("Total volume", format="%d"),
            "Companies": st.column_config.NumberColumn("Companies", format="%d")
        }
    )
with s2:
    fig_volume = px.bar(
        sector_df.sort_values("Total_Volume", ascending=True),
        x="Total_Volume", y="Sector", orientation="h",
        color="Total_Volume", color_continuous_scale=["#24415f", "#63a8ff"],
        title="Trading volume by sector"
    )
    fig_volume.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", height=430,
        margin=dict(l=10,r=10,t=55,b=20),
        coloraxis_showscale=False, xaxis_title="Shares traded", yaxis_title=""
    )
    st.plotly_chart(fig_volume, use_container_width=True)

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:14px 0 4px 0">
  <div style="color:#19d3a2;font-weight:700;letter-spacing:1.5px;font-size:11px">
    NIFTY 50 MARKET INTELLIGENCE
  </div>
  <div style="color:#8295ad;font-size:11px;margin-top:7px">
    Educational analytics project · Data from Yahoo Finance · Not investment advice
  </div>
</div>
""", unsafe_allow_html=True)
st.caption(f"Dashboard generated: {datetime.now().strftime('%d %b %Y · %H:%M:%S')}")
