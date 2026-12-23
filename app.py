import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date

# ============================================================
# NIFTY 50 MARKET INTELLIGENCE — educational dashboard
# Data is supplied by Yahoo Finance and may be delayed/incomplete.
# ============================================================
st.set_page_config(page_title="NIFTY 50 | Market Intelligence", page_icon="📈", layout="wide", initial_sidebar_state="expanded")


st.markdown("""
<style>
.creator-bar {
    text-align: right;
    font-size: 14px;
    font-weight: bold;
    color: #ffffff;
    padding: 10px;
    letter-spacing: 1px;
}

.creator-bar span {
    color: #19d3a2;
}

.welcome-box {
    padding: 25px;
    text-align: center;
    border-radius: 18px;
    background: linear-gradient(120deg, #102b46, #075b50);
    border: 1px solid #19d3a2;
    animation: welcome 1.5s ease-out;
    margin-bottom: 20px;
}

.welcome-box h1 {
    color: #19d3a2;
}

.thankyou-box {
    padding: 25px;
    text-align: center;
    border-radius: 18px;
    background: #102b46;
    border: 1px solid #19d3a2;
    margin: 20px 0;
}

.thankyou-box h2 {
    color: #19d3a2;
}

@keyframes welcome {
    from {
        opacity: 0;
        transform: translateY(-25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
</style>
""", unsafe_allow_html=True)

</style>
""", unsafe_allow_html=True)
st.markdown("""
.welcome-box {
    padding: 25px;
    text-align: center;
    border-radius: 18px;
    background: linear-gradient(120deg, #102b46, #075b50);
    border: 1px solid #19d3a2;
    animation: welcome 1.5s ease-out;
    margin-bottom: 20px;
}

.welcome-box h1 {
    color: #19d3a2;
}

.thankyou-box {
    padding: 25px;
    text-align: center;
    border-radius: 18px;
    background: #102b46;
    border: 1px solid #19d3a2;
    margin: 20px 0;
}

.thankyou-box h2 {
    color: #19d3a2;
}

@keyframes welcome {
    from {
        opacity: 0;
        transform: translateY(-25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

</style>
""", unsafe_allow_html=True)

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{--bg:#08111f;--panel:#101d30;--muted:#91a3b9;--white:#eef5ff;--green:#19d3a2;--red:#ff647c;--blue:#63a8ff;--line:rgba(148,163,184,.16)}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
st.markdown("""
      .stApp{background:radial-gradient(circle at 82% 0%,rgba(40,104,160,.16),transparent 28%),linear-gradient(135deg,#07101d 0%,#0a1525 55%,#08111f 100%);color:var(--white)}
[data-testid="stHeader"]{background:rgba(8,17,31,.85)}
[data-testid="stSidebar"]{background:#0b1727;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:#eaf2ff}
.block-container{padding-top:1.5rem;padding-bottom:3rem;max-width:1550px}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:var(--white)!important}
p,label,.stCaption{color:var(--muted)}
.hero{padding:28px 30px;border:1px solid rgba(99,168,255,.22);border-radius:22px;background:linear-gradient(115deg,rgba(21,49,78,.96),rgba(13,29,48,.88));box-shadow:0 18px 55px rgba(0,0,0,.22);margin-bottom:20px}
.eyebrow{color:var(--green);font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-bottom:8px}
.hero-title{font:700 32px 'Space Grotesk',sans-serif;color:#f3f8ff;margin:0}
.hero-sub{color:#a9bbd1;margin-top:8px;font-size:14px}
.panel{background:rgba(16,29,48,.88);border:1px solid var(--line);border-radius:18px;padding:18px 20px;margin-bottom:14px}
.stButton button{background:linear-gradient(90deg,#087f68,#10b98d);color:white;border:0;border-radius:10px;font-weight:700}
.stButton button:hover{border:1px solid #54e7c0;color:white}
hr{border-color:var(--line)}
footer{visibility:hidden}#MainMenu{visibility:hidden}
</style>
""", unsafe_allow_html=True)

# NIFTY 50 constituent snapshot: 22 Dec 2026. Membership can change at index reviews.
companies = [
    ("ADANIENT","Adani Enterprises","Metals & Mining"),
    ("ADANIPORTS","Adani Ports","Services"),
    ("APOLLOHOSP","Apollo Hospitals","Healthcare"),
    ("ASIANPAINT","Asian Paints","Consumer Durables"),
    ("AXISBANK","Axis Bank","Financial Services"),
    ("BAJAJ-AUTO","Bajaj Auto","Automobile"),
    ("BAJFINANCE","Bajaj Finance","Financial Services"),
    ("BAJAJFINSV","Bajaj Finserv","Financial Services"),
    ("BEL","Bharat Electronics","Capital Goods"),
    ("BHARTIARTL","Bharti Airtel","Telecom"),
    ("BSE","BSE Ltd","Financial Services"),
    ("CIPLA","Cipla","Healthcare"),
    ("COALINDIA","Coal India","Oil & Gas"),
    ("DRREDDY","Dr Reddys Laboratories","Healthcare"),
    ("EICHERMOT","Eicher Motors","Automobile"),
    ("ETERNAL","Eternal","Consumer Services"),
    ("GRASIM","Grasim Industries","Construction Materials"),
    ("HCLTECH","HCL Technologies","IT"),
    ("HDFCBANK","HDFC Bank","Financial Services"),
    ("HDFCLIFE","HDFC Life Insurance","Financial Services"),
    ("HINDALCO","Hindalco Industries","Metals & Mining"),
    ("HINDUNILVR","Hindustan Unilever","FMCG"),
    ("ICICIBANK","ICICI Bank","Financial Services"),
    ("INFY","Infosys","IT"),
    ("INDIGO","InterGlobe Aviation","Services"),
    ("ITC","ITC","FMCG"),
    ("JIOFIN","Jio Financial Services","Financial Services"),
    ("JSWSTEEL","JSW Steel","Metals & Mining"),
    ("KOTAKBANK","Kotak Mahindra Bank","Financial Services"),
    ("LT","Larsen & Toubro","Construction"),
    ("M&M","Mahindra & Mahindra","Automobile"),
    ("MARUTI","Maruti Suzuki","Automobile"),
    ("MAXHEALTH","Max Healthcare","Healthcare"),
    ("NESTLEIND","Nestle India","FMCG"),
    ("NTPC","NTPC","Power"),
    ("ONGC","Oil & Natural Gas Corporation","Oil & Gas"),
    ("POWERGRID","Power Grid","Power"),
    ("RELIANCE","Reliance Industries","Oil & Gas"),
    ("SBILIFE","SBI Life Insurance","Financial Services"),
    ("SHRIRAMFIN","Shriram Finance","Financial Services"),
    ("SBIN","State Bank of India","Financial Services"),
    ("SUNPHARMA","Sun Pharmaceutical","Healthcare"),
    ("TCS","Tata Consultancy Services","IT"),
    ("TATACONSUM","Tata Consumer Products","FMCG"),
    ("TMPV","Tata Motors Passenger Vehicles","Automobile"),
    ("TATASTEEL","Tata Steel","Metals & Mining"),
    ("TECHM","Tech Mahindra","IT"),
    ("TITAN","Titan Company","Consumer Durables"),
    ("TRENT","Trent","Consumer Services"),
    ("ULTRACEMCO","UltraTech Cement","Construction Materials"),
]
company_df = pd.DataFrame(companies, columns=["Symbol","Company","Sector"])
company_df["Ticker"] = company_df["Symbol"] + ".NS"

@st.cache_data(ttl=900, show_spinner=False)
def get_market_data(period):
    records=[]
    for _, c in company_df.iterrows():
        try:
            hist=yf.Ticker(c["Ticker"]).history(period=period, interval="1d", auto_adjust=False)
            if hist.empty: continue
            hist=hist.dropna(subset=["Open","Close"])
            for dt,row in hist.iterrows():
                if pd.isna(row["Open"]) or row["Open"] == 0: continue
                records.append({"Date":dt,"Symbol":c["Symbol"],"Company":c["Company"],"Sector":c["Sector"],
                    "Open":float(row["Open"]),"Close":float(row["Close"]),"High":float(row["High"]),
                    "Low":float(row["Low"]),"Volume":int(row["Volume"]),
                    "Pct_Change":(float(row["Close"])-float(row["Open"]))/float(row["Open"])*100})
        except Exception:
            continue
    return pd.DataFrame(records)

def rsi(series, window=14):
    delta=series.diff(); gain=delta.clip(lower=0).rolling(window).mean(); loss=(-delta.clip(upper=0)).rolling(window).mean()
    rs=gain/loss.replace(0, pd.NA)
    return 100-(100/(1+rs))

def calc_macd(series):
    fast=series.ewm(span=12, adjust=False).mean(); slow=series.ewm(span=26, adjust=False).mean()
    line=fast-slow; signal=line.ewm(span=9, adjust=False).mean()
    return line,signal,line-signal

# Session-only demo state. Connect a database for cross-visitor persistence.
for key,default in {"watchlist":["RELIANCE","HDFCBANK","INFY"],"reviews":[],"portfolio":[],"quiz_score":0}.items():
    if key not in st.session_state: st.session_state[key]=default

with st.sidebar:
    st.markdown("## 📊 NIFTY 50")
    st.caption("MARKET INTELLIGENCE TERMINAL")
    st.markdown("---")
    period_label=st.selectbox("Historical period",["1 month","3 months","6 months","1 year","2 years","5 years"],index=3)
    period_map={"1 month":"1mo","3 months":"3mo","6 months":"6mo","1 year":"1y","2 years":"2y","5 years":"5y"}
    period=period_map[period_label]
    if st.button("↻ Refresh market data",use_container_width=True):
        get_market_data.clear(); st.rerun()
    st.markdown("---")
    st.caption("DATA SOURCE")
    st.info("Yahoo Finance daily historical data. Quotes may be delayed, incomplete or unavailable. This is an educational project, not an exchange feed.")


# CREATOR NAME AT THE TOP
st.markdown("""
<div class="creator-bar">
    CREATED BY <span>ABHIPSA SAHOO</span>
</div>
""", unsafe_allow_html=True)

# WELCOME ANIMATION
if "welcome_seen" not in st.session_state:
    st.session_state.welcome_seen = True

    st.markdown("""
    <div class="welcome-box">
        <h1>WELCOME TO NIFTY 50!</h1>
        <h3>Market Intelligence Dashboard</h3>
        <p>Explore India's leading companies,
        discover market trends and analyse sectors.</p>
        <p>Let's explore the market together!</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""<div class="hero"><div class="eyebrow">MARKET INTELLIGENCE • INDIA</div><div class="hero-title">NIFTY 50 ANALYTICS</div><div class="hero-sub">Explore 50 companies, compare market movements, study sectors and practise with a virtual portfolio.</div></div>""",unsafe_allow_html=True)

with st.spinner("Loading daily history for the NIFTY 50 companies…"):
    df=get_market_data(period)
if df.empty:
    st.error("Market data could not be retrieved right now. Please refresh or try again later.")
    st.stop()
df["Date"]=pd.to_datetime(df["Date"]).dt.tz_localize(None).dt.date
latest_date=df["Date"].max(); latest=df[df["Date"]==latest_date].copy()
if latest.empty: st.warning("No latest market records are available."); st.stop()

# Main dashboard
st.caption(f"Latest available trading date: **{latest_date}** · {latest['Symbol'].nunique()} of 50 companies returned data")
gainers=int((latest.Pct_Change>0).sum()); losers=int((latest.Pct_Change<0).sum()); avg=latest.Pct_Change.mean()
m1,m2,m3,m4=st.columns(4)
m1.metric("Companies with data",f"{latest.Symbol.nunique()}/50")
m2.metric("Gainers",gainers)
m3.metric("Losers",losers)
m4.metric("Average open-to-close",f"{avg:+.2f}%")

st.markdown("### 🔎 Company screener")
f1,f2=st.columns([1,2])
with f1: sector_pick=st.selectbox("Sector",["All sectors"]+sorted(latest.Sector.unique().tolist()))
with f2: search=st.text_input("Search company or NSE symbol",placeholder="Try Reliance, INFY, BSE…")
filtered=latest.copy()
if sector_pick!="All sectors": filtered=filtered[filtered.Sector==sector_pick]
if search.strip(): filtered=filtered[filtered.Company.str.contains(search,case=False,na=False)|filtered.Symbol.str.contains(search,case=False,na=False)]
show_cols=["Symbol","Company","Sector","Open","Close","High","Low","Pct_Change","Volume"]
st.dataframe(filtered[show_cols].sort_values("Pct_Change",ascending=False),use_container_width=True,hide_index=True,
    column_config={"Open":st.column_config.NumberColumn("Open ₹",format="₹%.2f"),"Close":st.column_config.NumberColumn("Close ₹",format="₹%.2f"),
    "High":st.column_config.NumberColumn("High ₹",format="₹%.2f"),"Low":st.column_config.NumberColumn("Low ₹",format="₹%.2f"),
    "Pct_Change":st.column_config.NumberColumn("Open→close %",format="%.2f%%"),"Volume":st.column_config.NumberColumn("Volume",format="%d")})

# Movers and sector chart
st.markdown("---\n### ⚡ Market pulse")
a,b=st.columns(2)
with a:
    movers=pd.concat([latest.nlargest(5,"Pct_Change"),latest.nsmallest(5,"Pct_Change")]).drop_duplicates("Symbol").sort_values("Pct_Change")
    movers["Direction"]=movers.Pct_Change.map(lambda x:"Gainer" if x>=0 else "Loser")
    fig=px.bar(movers,x="Pct_Change",y="Symbol",orientation="h",color="Direction",color_discrete_map={"Gainer":"#19d3a2","Loser":"#ff647c"},hover_data=["Company","Close"],title="Top movers · open-to-close %")
    fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=390,margin=dict(l=8,r=8,t=55,b=15))
    st.plotly_chart(fig,use_container_width=True)
with b:
    sector_df=latest.groupby("Sector").agg(Avg_Change=("Pct_Change","mean"),Total_Volume=("Volume","sum"),Companies=("Symbol","nunique")).reset_index()
    fig=px.bar(sector_df.sort_values("Avg_Change"),x="Avg_Change",y="Sector",orientation="h",color="Avg_Change",color_continuous_scale=["#ff647c","#20334b","#19d3a2"],color_continuous_midpoint=0,title="Sector performance · average %")
    fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=390,margin=dict(l=8,r=8,t=55,b=15),coloraxis_showscale=False)
    st.plotly_chart(fig,use_container_width=True)

st.markdown("### 🧩 Interactive market heatmap")
heat=latest[latest.Volume>0].copy()
if not heat.empty:
    fig=px.treemap(heat,path=["Sector","Symbol"],values="Volume",color="Pct_Change",color_continuous_scale=["#ff647c","#172b43","#19d3a2"],color_continuous_midpoint=0,hover_data={"Company":True,"Pct_Change":":.2f","Volume":":,"})
    fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",margin=dict(l=4,r=4,t=8,b=4),height=440)
    st.plotly_chart(fig,use_container_width=True)

# Tabs for interactive tools
st.markdown("---")
tabs=st.tabs(["📈 Stock explorer","⚖️ Compare","⭐ Watchlist","🧪 Technical analysis","🧮 Virtual portfolio","📥 Downloads","📝 Reviews","💚 Support","🧠 Market quiz"])

with tabs[0]:
    st.subheader("Individual company explorer")
    sym=st.selectbox("Choose a company",company_df.Symbol.tolist(),key="explorer_symbol")
    metric=st.radio("Chart type",["Line","Candlestick"],horizontal=True,key="explorer_chart")
    hist=df[df.Symbol==sym].sort_values("Date").copy()
    if hist.empty: st.warning("No historical data for this company in the selected period.")
    else:
        if metric=="Candlestick":
            chart=go.Figure(data=[go.Candlestick(x=hist.Date,open=hist.Open,high=hist.High,low=hist.Low,close=hist.Close,name=sym)])
            chart.update_layout(template="plotly_dark",height=470,title=f"{sym} · candlestick",xaxis_rangeslider_visible=True,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        else:
            chart=px.line(hist,x="Date",y="Close",title=f"{sym} · closing price",markers=False)
            chart.update_traces(line=dict(color="#19d3a2",width=2.5))
            chart.update_layout(template="plotly_dark",height=470,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",xaxis_rangeslider_visible=True)
        st.plotly_chart(chart,use_container_width=True)
        latest_row=hist.iloc[-1]
        c1,c2,c3=st.columns(3); c1.metric("Latest close",f"₹{latest_row.Close:,.2f}"); c2.metric("Day high",f"₹{latest_row.High:,.2f}"); c3.metric("Volume",f"{latest_row.Volume:,}")

with tabs[1]:
    st.subheader("Compare up to four companies")
    choices=st.multiselect("Select companies",company_df.Symbol.tolist(),default=["RELIANCE","HDFCBANK"],max_selections=4)
    if choices:
        comp=df[df.Symbol.isin(choices)].pivot_table(index="Date",columns="Symbol",values="Close")
        normalized=comp.apply(lambda col:col/col.dropna().iloc[0]*100 if col.notna().any() else col)
        fig=px.line(normalized,title="Normalized closing-price comparison (first available close = 100)")
        fig.update_layout(template="plotly_dark",height=430,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",yaxis_title="Index (100 = starting value)")
        st.plotly_chart(fig,use_container_width=True)
    else: st.info("Select at least one company to compare.")

with tabs[2]:
    st.subheader("Your watchlist")
    add=st.selectbox("Add a company",company_df.Symbol.tolist(),key="watch_add")
    if st.button("＋ Add to watchlist"):
        if add not in st.session_state.watchlist: st.session_state.watchlist.append(add)
        st.rerun()
    if st.session_state.watchlist:
        watch=latest[latest.Symbol.isin(st.session_state.watchlist)][["Symbol","Company","Close","Pct_Change"]]
        st.dataframe(watch,use_container_width=True,hide_index=True)
        remove=st.selectbox("Remove a company",st.session_state.watchlist,key="watch_remove")
        if st.button("Remove selected"):
            st.session_state.watchlist.remove(remove); st.rerun()
    else: st.info("Your watchlist is empty. Add a company above.")
    st.caption("Watchlist is saved for this browser session only. A database is needed to sync it across devices or visitors.")

with tabs[3]:
    st.subheader("Technical indicators · learning tool")
    tech_sym=st.selectbox("Company for indicators",company_df.Symbol.tolist(),key="tech_symbol")
    tech=df[df.Symbol==tech_sym].sort_values("Date").copy()
    if len(tech)<30: st.warning("Not enough historical observations to calculate these indicators.")
    else:
        tech["MA20"]=tech.Close.rolling(20).mean(); tech["MA50"]=tech.Close.rolling(50).mean(); tech["RSI14"]=rsi(tech.Close)
        macd,signal,histogram=calc_macd(tech.Close); tech["MACD"]=macd; tech["Signal"]=signal
        pricefig=go.Figure(); pricefig.add_trace(go.Scatter(x=tech.Date,y=tech.Close,name="Close")); pricefig.add_trace(go.Scatter(x=tech.Date,y=tech.MA20,name="MA20")); pricefig.add_trace(go.Scatter(x=tech.Date,y=tech.MA50,name="MA50"))
        pricefig.update_layout(template="plotly_dark",height=390,title=f"{tech_sym} · price and moving averages",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(pricefig,use_container_width=True)
        rfig=px.line(tech,x="Date",y="RSI14",title="RSI (14-period)"); rfig.add_hline(y=70,line_dash="dash"); rfig.add_hline(y=30,line_dash="dash"); rfig.update_layout(template="plotly_dark",height=260,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(rfig,use_container_width=True)
        mfig=go.Figure(); mfig.add_trace(go.Scatter(x=tech.Date,y=tech.MACD,name="MACD")); mfig.add_trace(go.Scatter(x=tech.Date,y=tech.Signal,name="Signal")); mfig.update_layout(template="plotly_dark",height=260,title="MACD",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(mfig,use_container_width=True)
        st.caption("Indicators are mathematical summaries of historical prices, not forecasts or buy/sell signals.")

with tabs[4]:
    st.subheader("Virtual portfolio simulator")
    st.info("Practice-only simulator. No real money, brokerage account or trades are involved.")
    p1,p2,p3=st.columns(3)
    with p1: p_sym=st.selectbox("Company",company_df.Symbol.tolist(),key="portfolio_symbol")
    with p2: qty=st.number_input("Virtual quantity",min_value=1,step=1,value=1)
    with p3: price=float(latest.loc[latest.Symbol==p_sym,"Close"].iloc[0]) if (latest.Symbol==p_sym).any() else 0.0; st.metric("Latest available close",f"₹{price:,.2f}")
    if st.button("＋ Add virtual holding"):
        st.session_state.portfolio.append({"Symbol":p_sym,"Quantity":int(qty),"Entry reference price":price,"Added":str(date.today())}); st.rerun()
    if st.session_state.portfolio:
        pf=pd.DataFrame(st.session_state.portfolio)
        now_map=latest.set_index("Symbol").Close.to_dict(); pf["Latest reference price"]=pf.Symbol.map(now_map); pf["Hypothetical value"]=pf.Quantity*pf["Latest reference price"]
        st.dataframe(pf,use_container_width=True,hide_index=True)
        st.metric("Hypothetical portfolio value",f"₹{pf['Hypothetical value'].sum():,.2f}")
        if st.button("Clear virtual portfolio"): st.session_state.portfolio=[]; st.rerun()
    st.caption("This simulator does not account for fees, taxes, dividends or real execution prices.")

with tabs[5]:
    st.subheader("Download centre")
    export_period=st.selectbox("Choose export",["Latest available day","All historical data in selected period"],key="export_choice")
    export_df=latest if export_period=="Latest available day" else df
    st.download_button("⬇ Download CSV",data=export_df.to_csv(index=False).encode("utf-8"),file_name="nifty50_market_data.csv",mime="text/csv")
    st.caption("CSV contains the data returned by Yahoo Finance for the selected period.")

with tabs[6]:
    st.subheader("Visitor reviews")
    st.write("Share feedback about the dashboard. Please do not post personal contact details.")
    with st.form("review_form",clear_on_submit=True):
        reviewer=st.text_input("Display name (optional)",max_chars=35)
        rating=st.slider("Your rating",1,5,5)
        review_text=st.text_area("Your review",max_chars=600,placeholder="What did you find useful? What could be improved?")
        submitted=st.form_submit_button("Submit review")
        if submitted:
            if not review_text.strip(): st.warning("Please write a short review before submitting.")
            else:
                st.session_state.reviews.insert(0,{"Name":reviewer.strip() or "Visitor","Rating":int(rating),"Review":review_text.strip(),"Date":datetime.now().strftime("%d %b %Y %H:%M")})
                st.success("Thank you! Your review is visible in this session.")
    if st.session_state.reviews:
        avg_rating=sum(x["Rating"] for x in st.session_state.reviews)/len(st.session_state.reviews)
        st.metric("Session review average",f"{avg_rating:.1f}/5",f"{len(st.session_state.reviews)} review(s)")
        for item in st.session_state.reviews:
            st.markdown(f"**{'★'*item['Rating']}{'☆'*(5-item['Rating'])}** · {item['Name']} · {item['Date']}")
            st.write(item["Review"]); st.divider()
    else: st.info("No reviews yet. Be the first to share feedback!")
    st.warning("Important: this starter version stores reviews only for the current session. To make reviews visible to every visitor permanently, connect a database such as Supabase before publishing this feature as a public review system.")

with tabs[7]:
    st.subheader("Support this educational project")
    st.write("If you find this free dashboard useful, you may choose to support its development. Supporting is entirely optional.")
    st.info("Payment collection is not switched on in this starter file. Because payment accounts and donations involve financial and legal requirements, ask a parent or guardian to manage any payment-provider account and verify the rules before adding a payment link.")
    st.caption("Once an adult has arranged an approved payment page, its public URL can be added as a Streamlit secret named SUPPORT_URL. Until then, no payment button is shown.")
    try:
        support_url=st.secrets.get("SUPPORT_URL","")
    except Exception:
        support_url=""
    if support_url:
        st.link_button("Support the project (optional)",support_url)
    else:
        st.caption("Support link: not configured.")

with tabs[8]:
    st.subheader("Market knowledge quiz")
    questions=[("What does NIFTY 50 represent?",["A basket of 50 major NSE companies","A single company","A fixed bank interest rate"],0),
        ("What does trading volume measure?",["Number of shares traded","Company profit","Share face value"],0),
        ("What is a moving average?",["An average price over a chosen period","A guaranteed future price","A company dividend"],0)]
    for i,(question,opts,correct) in enumerate(questions):
        answer=st.radio(question,opts,key=f"quiz_{i}")
        if st.button(f"Check answer {i+1}",key=f"quiz_check_{i}"):
            if opts.index(answer)==correct: st.success("Correct!")
            else: st.info(f"Not quite. Correct answer: {opts[correct]}.")

st.markdown("---")
st.caption(f"NIFTY 50 MARKET INTELLIGENCE · Educational analytics project · Yahoo Finance data · Dashboard generated {datetime.now().strftime('%d %b %Y, %H:%M:%S')}")
st.caption("Not investment advice. Data may be delayed, incomplete or inaccurate. Always verify information with official exchange sources.")
st.markdown("""
<hr>
<div style="text-align:center; padding:15px;">
    <h4>Created by Abhipsa Sahoo</h4>
    <p>NIFTY 50 Market Intelligence Dashboard</p>
    <p>© 2026 | All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)
