"""
Capture Workspace Dashboard - MOCK ECOS Pursuit (BI Prototype v2)
Streamlit + Plotly. ALL DATA IS FICTIONAL.
Run locally:  streamlit run app.py
"""
from datetime import date
from io import BytesIO

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Capture Workspace - MOCK ECOS", page_icon="🎯", layout="wide")

# ============================================================
# 1. SETTINGS AND MOCK DATA
# ============================================================
META = {
    "title": "Mock ECOS - Enterprise Cyber Operations Support",
    "gate_name": "Gate 3 - Bid Decision",
    "gate_date": date(2026, 12, 9),
    "proposal_due": "2027-02-26",
    "capture_manager": "Kyle (mock)",
}
COMPETITORS = ["Sentinel (Inc.)", "Northbridge", "Apex", "Keystone"]
INCUMBENT = "Sentinel (Inc.)"
ODC, ESCALATION, YEARS = 45_000, 0.03, 5
COLORS = ["#13A89E", "#0B2545", "#E07A5F", "#8D99AE", "#E9B949"]

FACTS = [
    ("Opportunity", "Enterprise Cyber Operations Support (ECOS) - MOCK"),
    ("Agency", "DHS component (fictional)"),
    ("Solicitation", "MOCK-DHS-ECOS-27 (RFP expected 15 Jan 2027)"),
    ("Vehicle", "Mock multiple-award IDIQ (we hold a seat)"),
    ("NAICS", "541512 (mock)"),
    ("Set-aside", "Full and open (mock)"),
    ("Contract type", "Hybrid FFP / T&M (mock)"),
    ("Period of performance", "1 base + 4 option years"),
    ("Incumbent", "Sentinel Federal (mock), PoP ends 30 Sep 2027"),
    ("Capture manager", "Kyle (mock)"),
]

SWOT = {
    "subject": "Sentinel Federal (incumbent, mock)",
    "Strengths": ["Five years on the account", "Cleared SOC staff in place", "61% of vehicle obligations with DHS"],
    "Weaknesses": ["Late CDRLs in FY26", "Night-shift SOC staffing gap", "No automation roadmap shared with customer"],
    "Opportunities": ["Could lock in staff with retention bonuses", "Could pitch a low-risk 'no transition' story"],
    "Threats": ["Customer wants modernization, not status quo", "Protest risk if it loses"],
}


def default_frames():
    """Each DataFrame = one workbook tab. One row per record."""
    return {
        "Rates": pd.DataFrame({
            "LCAT": ["Program Manager", "Sr. Cyber Engineer", "Cyber Analyst", "Systems Administrator", "Help Desk Tier 2"],
            "Hours": [1920, 3840, 11520, 7680, 5760],
            "Our rate": [185.0, 172.0, 158.0, 128.0, 72.0],
            "Sentinel (Inc.)": [192, 180, 162, 135, 78],
            "Northbridge": [178, 165, 150, 122, 68],
            "Apex": [205, 190, 175, 140, 82],
            "Keystone": [181, 170, 155, 126, 70],
            "Rate source": ["Mock estimate"] * 5,
        }),
        "Scorecard": pd.DataFrame([
            ["Customer relationship", 15, 3, "Two meetings with deputy CIO; no PM access yet (mock)."],
            ["Technical fit", 15, 4, "SOC, vulnerability management, and RMF match our core work (mock)."],
            ["Past performance", 15, 4, "Two relevant DHS references, Exceptional CPARS (mock)."],
            ["Competitive position", 15, 3, "Entrenched incumbent; Northbridge undercuts on price (mock)."],
            ["Price-to-win", 15, 3, "Below competitor average but above the low bidder (mock)."],
            ["Staffing / clearances", 10, 2, "4 of 16 positions need TS/SCI; 2 candidates identified (mock)."],
            ["Contract vehicle", 5, 5, "We hold a seat on the mock IDIQ."],
            ["Strategic value", 10, 4, "Anchor account for DHS cyber growth in the AOP (mock)."],
        ], columns=["Criterion", "Weight", "Score", "Rationale"]),
        "Schedule": pd.DataFrame([
            ["Capture", "Capture & shaping", "2026-09-01", "2027-01-15"],
            ["Gates", "Gate 2 - Pursue", "2026-10-14", None],
            ["Gates", "Gate 3 - Bid Decision", "2026-12-09", None],
            ["Gates", "Gate 4 - Proposal Kickoff", "2027-01-19", None],
            ["Proposal", "Proposal development", "2027-01-15", "2027-02-26"],
            ["Proposal", "Pink Team", "2027-02-02", None],
            ["Proposal", "Red Team", "2027-02-16", None],
            ["Proposal", "Gold Team", "2027-02-23", None],
            ["Government", "Evaluation", "2027-02-26", "2027-06-15"],
            ["Government", "Incumbent PoP ends", "2027-09-30", None],
        ], columns=["Group", "Item", "Start", "End"]),
        "Competitors": pd.DataFrame([
            ["Sentinel Federal", "Incumbent", "Yes", "Customer intimacy, cleared staff in place", "Late CDRLs and SOC staffing gap in FY26 (mock)", "Holds current rates, light discount", "High", "Sentinel (Inc.)"],
            ["Northbridge Systems", "Challenger", "Yes", "Lowest rates, aggressive pricing", "Thin DHS past performance; high turnover", "Price-driven", "High", "Northbridge"],
            ["Apex Mission Solutions", "Large business", "Yes", "Deep bench, Zero Trust tooling", "Highest rates; overhead-heavy", "Premium", "Medium", "Apex"],
            ["Keystone Digital", "Mid-tier", "No (would team)", "Strong SOC automation offering", "Must team in; no prime seat", "Near parity", "Low", "Keystone"],
        ], columns=["Competitor", "Position", "On vehicle", "Key strength", "Key weakness", "Price posture", "Threat", "Rate key"]),
        "Vehicle": pd.DataFrame([
            [1, "Apex Mission Solutions", 41, 312, 22],
            [2, "Sentinel Federal", 27, 148, 61],
            [3, "Our company", 12, 64, 38],
            [4, "Northbridge Systems", 9, 31, 15],
        ], columns=["Rank", "Awardee", "Task orders", "Obligated ($M)", "DHS share (%)"]),
        "Themes": pd.DataFrame([
            ["24x7 SOC with no coverage gaps", "Night-shift staffing gaps under the incumbent", "Floater analyst pool plus a cleared bench of 3", "Every SOC seat is filled every shift", "MOCK: 99.6% shift-fill rate on prior DHS SOC - replace with real reference"],
            ["Automation that pays for itself", "CIO modernization mandate", "SOAR playbooks for the top 20 alert types", "Faster triage without adding headcount", "MOCK: 38% reduction in mean time to triage - real proof needed"],
            ["Transition with no gaps", "Fear of disruption", "30-day transition; right of first refusal for incumbent staff", "Mission continuity from day one", "MOCK: 85% incumbent retention on two takeovers - real proof needed"],
        ], columns=["Theme", "Hot button", "Feature", "Benefit", "Proof"]),
        "Ghost": pd.DataFrame([
            ["Sentinel", "SOC staffing gaps", "Show staffing coverage metrics and the floater model in the management volume"],
            ["Northbridge", "Turnover; thin DHS past performance", "Highlight retention rate and DHS references; give price realism its own section"],
            ["Apex", "Premium pricing", "Stress large-business capability at a mid-tier price"],
        ], columns=["Competitor", "Weakness", "How we ghost it"]),
        "Risks": pd.DataFrame([
            ["R-01", "TS/SCI staffing shortfall", 5, 5, "Contingent offers; cleared SOC teaming partner", "Kyle", "2026-12-18", "In progress"],
            ["R-02", "Northbridge undercuts on price", 3, 5, "PTW scrub of Analyst and Sys Admin wrap rates", "Pricing lead", "2027-01-08", "Open"],
            ["R-03", "Incumbent locks in staff", 3, 3, "Recruiting outreach; retention bonus pool", "Recruiting", "2027-01-15", "Open"],
            ["R-04", "RFP slips past Q2", 2, 3, "Keep B&P phased; check forecast monthly", "Kyle", "2027-01-31", "In progress"],
            ["R-05", "Past performance not current", 2, 3, "Refresh CPARS and reference letters", "Proposal manager", "2026-12-20", "Closed"],
        ], columns=["ID", "Risk", "Likelihood", "Impact", "Mitigation", "Owner", "Due", "Status"]),
        "Checklist": pd.DataFrame([
            ["Customer hot buttons validated", "Complete", "Meeting notes x3", "3 hot buttons, each tied to a meeting note", "Complete"],
            ["Incumbent analysis", "Complete", "SWOT + CPARS", "SWOT and CPARS review attached", "Complete"],
            ["Competitor rate comparison (4)", "Complete", "Rates tab", "All 4 sourced; 2 are estimates", "Complete"],
            ["Vehicle position confirmed", "Complete", "IDIQ award letter", "Seat verified on mock IDIQ", "Complete"],
            ["Win themes with proof", "Complete", "STW tab", "2 of 3 themes still use placeholder proof", "At risk"],
            ["Teaming strategy", "In progress", "", "No signed NDA with SOC partner", "At risk"],
            ["Staffing plan / key personnel", "In progress", "", "2 of 4 cleared positions unfilled", "Gap"],
            ["PTW analysis", "Complete", "PTW tab", "Low-bidder scenario modeled", "Complete"],
            ["B&P budget estimate", "Complete", "B&P request", "Submitted for approval at Gate 3", "Complete"],
            ["Draft compliance shred", "Complete", "Shred tab", "Draft RFP shredded to shall level", "Complete"],
        ], columns=["Item", "Self-rating", "Evidence", "Challenger finding", "Status"]),
        "Shred": pd.DataFrame([
            ["C-3.2.1", "PWS 3.2.1", "The contractor shall provide 24x7x365 SOC monitoring.", "shall", "L.4.2.1", "M.2 Factor 1", "Tech Vol / SOC lead", "Drafted"],
            ["C-3.2.4", "PWS 3.2.4", "The contractor shall deliver a monthly threat report within 5 business days of month end.", "shall", "L.4.2.3", "M.2 Factor 1", "Tech Vol / Reporting lead", "Assigned"],
            ["C-5.1", "PWS 5.1", "Key personnel must hold an active TS/SCI at time of proposal.", "must", "L.4.3.1", "M.3 Factor 2", "", "Unassigned"],
        ], columns=["Req ID", "Source", "Requirement", "Trigger", "Section L", "Section M", "Volume / owner", "Status"]),
        "Actions": pd.DataFrame([
            ["Approve B&P and teaming authority at Gate 3", "Leadership", "2026-12-09", "Not started"],
            ["Sign NDA and term sheet with cleared SOC partner", "Kyle", "2026-12-18", "In progress"],
            ["Replace placeholder proof points in win themes", "Kyle", "2026-12-18", "In progress"],
            ["PTW scrub on Analyst and Sys Admin rates", "Pricing lead", "2027-01-08", "Not started"],
        ], columns=["Action", "Owner", "Due", "Status"]),
    }


REQUIRED_COLUMNS = {k: list(v.columns) for k, v in default_frames().items()}

# ============================================================
# 2. HELPERS
# ============================================================
TAGS = {"High": "🔴", "Medium": "🟠", "Low": "🟢", "Open": "🔴", "In progress": "🟠", "Closed": "🟢",
        "Complete": "🟢", "At risk": "🟠", "Gap": "🔴", "Drafted": "🟢", "Assigned": "🟠", "Unassigned": "🔴",
        "Done": "🟢", "Not started": "🔴", "Overdue": "🔴", "Escalate": "🔴", "Lowest": "🟢",
        "Below avg, above low": "🟠", "Above avg": "🔴", "Go": "🟢", "Review": "🟠", "No-Go": "🔴",
        "Ready": "🟢", "Gap - no evidence": "🔴"}


def tag(s):
    return f"{TAGS.get(s, '⚪')} {s}" if isinstance(s, str) and s else ""


def usd(n, d=0):
    return f"${n:,.{d}f}"


def usd_m(n):
    return f"${n / 1e6:.1f}M"


def pct(n):
    return f"{n:+.1%}"


def md(s):
    """Escape $ so Streamlit markdown does not render it as math."""
    return s.replace("$", "\\$")


def kpi(col, label, value, detail=""):
    col.metric(label, value)
    if detail:
        col.caption(md(detail))


def to_excel(frames):
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as xw:
        for name, df in frames.items():
            df.to_excel(xw, sheet_name=name, index=False)
    return buf.getvalue()


# ============================================================
# 3. CALCULATIONS (the "workbook" logic)
# ============================================================
def calc_pricing(df):
    df = df.copy()
    df["Comp avg"] = df[COMPETITORS].mean(axis=1)
    df["Comp low"] = df[COMPETITORS].min(axis=1)
    df["Delta vs avg"] = df["Our rate"] / df["Comp avg"] - 1
    df["Position"] = ["Lowest" if u <= lo else ("Below avg, above low" if u < a else "Above avg")
                      for u, lo, a in zip(df["Our rate"], df["Comp low"], df["Comp avg"])]
    our = float((df["Hours"] * df["Our rate"]).sum())
    comp = {c: float((df["Hours"] * df[c]).sum()) for c in COMPETITORS}
    avg = sum(comp.values()) / len(comp)
    low = min(comp, key=comp.get)
    base = our + ODC
    five = sum(base * (1 + ESCALATION) ** n for n in range(YEARS))
    return dict(df=df, our=our, comp=comp, avg=avg, low=low, base=base, five=five,
                vs_avg=our / avg - 1, vs_inc=our / comp[INCUMBENT] - 1, vs_low=our / comp[low] - 1)


def calc_score(df):
    df = df.copy()
    df["Weighted pts"] = df["Weight"] * df["Score"] / 5
    total_w = df["Weight"].sum() or 1
    total = df["Weighted pts"].sum() / total_w * 100
    rec = "Go" if total >= 70 else ("Review" if total >= 50 else "No-Go")
    return df, total, rec


def calc_risks(df, as_of):
    df = df.copy()
    df["Score"] = df["Likelihood"] * df["Impact"]
    due = pd.to_datetime(df["Due"]).dt.date
    is_open = df["Status"] != "Closed"
    df["Flag"] = ["Escalate" if s >= 15 and o else ("Overdue" if d < as_of and o else "")
                  for s, d, o in zip(df["Score"], due, is_open)]
    return df.sort_values("Score", ascending=False)


def calc_checklist(df):
    df = df.copy()
    df["Evidence"] = df["Evidence"].fillna("")
    df["Challenger check"] = ["Gap - no evidence" if s == "Complete" and not e else ("Ready" if e else "Gap")
                              for s, e in zip(df["Self-rating"], df["Evidence"])]
    counts = {k: int((df["Status"] == k).sum()) for k in ["Complete", "At risk", "Gap"]}
    return df, counts


# ============================================================
# 4. CHARTS
# ============================================================
def gauge(total):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=total, number={"suffix": " / 100"},
        gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#0B2545"},
               "steps": [{"range": [0, 50], "color": "#FDECEA"}, {"range": [50, 70], "color": "#FFF4E5"},
                         {"range": [70, 100], "color": "#E6F4EA"}],
               "threshold": {"line": {"color": "#13A89E", "width": 4}, "value": 70}}))
    fig.update_layout(height=260, margin=dict(t=30, b=10, l=30, r=30))
    return fig


def gantt(df, as_of):
    df = df.copy()
    df["Start"] = pd.to_datetime(df["Start"])
    df["End"] = pd.to_datetime(df["End"])
    bars, ms = df[df["End"].notna()], df[df["End"].isna()]
    fig = px.timeline(bars, x_start="Start", x_end="End", y="Item", color="Group", color_discrete_sequence=COLORS)
    fig.add_trace(go.Scatter(x=ms["Start"], y=ms["Item"], mode="markers", name="Milestone",
                             marker=dict(symbol="diamond", size=14, color="#B71C1C"),
                             hovertemplate="%{y}: %{x|%d %b %Y}<extra></extra>"))
    for d, label in [(as_of.strftime("%Y-%m-%d"), "Today"), (META["proposal_due"], "Proposal due")]:
        fig.add_vline(x=d, line_dash="dash", line_color="#B71C1C")
        fig.add_annotation(x=d, y=1.06, yref="paper", text=label, showarrow=False, font=dict(color="#B71C1C"))
    fig.update_yaxes(categoryorder="array", categoryarray=df["Item"].tolist()[::-1], title=None)
    fig.update_layout(height=460, margin=dict(t=40, b=10), legend_title=None)
    return fig


def risk_heatmap(df):
    z = [[l * i for l in range(1, 6)] for i in range(1, 6)]
    text = [["" for _ in range(5)] for _ in range(5)]
    for _, r in df.iterrows():
        i, l = int(r["Impact"]) - 1, int(r["Likelihood"]) - 1
        label = r["ID"] + (" (closed)" if r["Status"] == "Closed" else "")
        text[i][l] = (text[i][l] + "<br>" if text[i][l] else "") + label
    fig = go.Figure(go.Heatmap(z=z, x=[1, 2, 3, 4, 5], y=[1, 2, 3, 4, 5], text=text, texttemplate="%{text}",
                               colorscale=[[0, "#E6F4EA"], [0.5, "#FFF4E5"], [1, "#FDECEA"]], showscale=False,
                               hovertemplate="Likelihood %{x}, Impact %{y}<br>%{text}<extra></extra>"))
    fig.update_layout(xaxis_title="Likelihood", yaxis_title="Impact", height=380, margin=dict(t=20, b=10))
    return fig


# ============================================================
# 5. STATE AND SIDEBAR (what-if controls show on every page)
# ============================================================
if "frames" not in st.session_state:
    st.session_state.frames = default_frames()
F = st.session_state.frames


def reset_whatif():
    for k in [k for k in st.session_state.keys() if str(k).startswith(("rate_", "w_"))]:
        del st.session_state[k]


PAGES = ["Home", "Opportunity Overview", "C-Suite BLUF", "Pricing", "Competitive Intel / Black Hat",
         "Capture Strategy / STW", "Risk & Mitigation", "Gate Checklist", "Compliance Shred", "Actions", "Data"]

st.sidebar.title("🎯 Capture Workspace")
st.sidebar.caption("⚠️ FICTIONAL MOCK DATA - prototype")
page = st.sidebar.radio("Dashboard", PAGES)
as_of = st.sidebar.date_input("Data as of", value=date.today())

with st.sidebar.expander("What-if: our rates ($/hr)"):
    our_rates = [st.number_input(r["LCAT"], min_value=0.0, max_value=1000.0, value=float(r["Our rate"]),
                                 step=0.5, key=f"rate_{i}") for i, r in F["Rates"].iterrows()]
with st.sidebar.expander("What-if: scorecard weights"):
    weights = [st.number_input(r["Criterion"], min_value=0, max_value=100, value=int(r["Weight"]),
                               step=1, key=f"w_{i}") for i, r in F["Scorecard"].iterrows()]
st.sidebar.button("Reset what-ifs", on_click=reset_whatif)

rates = F["Rates"].copy()
rates["Our rate"] = our_rates
score_in = F["Scorecard"].copy()
score_in["Weight"] = weights

PR = calc_pricing(rates)
SC, TOTAL, REC = calc_score(score_in)
CK, CK_COUNTS = calc_checklist(F["Checklist"])
RK = calc_risks(F["Risks"], as_of)


def bluf():
    verdict = {"Go": "GO", "Review": "GO (conditional)", "No-Go": "NO-GO"}[REC]
    low_txt = (f"**{PR['low']} is still {PR['vs_low']:.1%} lower** on labor" if PR["vs_low"] > 0
               else "we are the **low bidder** on labor")
    msg = (f"**Recommendation: {verdict}** - gate scorecard {TOTAL:.0f}/100 ({REC}). "
           f"{META['title']} is a {usd_m(PR['five'])}, {YEARS}-year recompete on a vehicle we hold. "
           f"Our labor price is **{pct(PR['vs_avg'])}** vs. the four-competitor average and "
           f"**{pct(PR['vs_inc'])}** vs. the incumbent, but {low_txt}.  \n"
           "**Decision needed:** approve B&P budget and authorize teaming with a cleared SOC partner by 18 Dec.")
    box = {"Go": st.success, "Review": st.warning, "No-Go": st.error}[REC]
    box(md(msg), icon="🎯")


# ============================================================
# 6. PAGES
# ============================================================
if page == "Home":
    st.title(META["title"])
    st.caption(f"{META['gate_name']} | Capture manager: {META['capture_manager']} | Data as of {as_of:%d %b %Y}")
    bluf()
    c = st.columns(4)
    kpi(c[0], "Next gate", f"{(META['gate_date'] - as_of).days} days", f"{META['gate_name']} - {META['gate_date']:%d %b %Y}")
    kpi(c[1], f"Estimated value ({YEARS} yr)", usd_m(PR["five"]), f"Base yr {usd(PR['base'])}, {ESCALATION:.0%} escalation")
    kpi(c[2], "Price vs. competitor avg", pct(PR["vs_avg"]), "Base-year labor (mock)")
    kpi(c[3], "Gate checklist", f"{CK_COUNTS['Complete']} of {len(CK)}", f"{CK_COUNTS['At risk']} at risk, {CK_COUNTS['Gap']} gap")
    left, right = st.columns(2)
    with left:
        st.subheader("Gate score")
        st.plotly_chart(gauge(TOTAL))
    with right:
        st.subheader("Checklist status")
        fig = px.pie(names=list(CK_COUNTS), values=list(CK_COUNTS.values()), hole=0.55, color=list(CK_COUNTS),
                     color_discrete_map={"Complete": "#1E7B34", "At risk": "#E89B00", "Gap": "#B71C1C"})
        fig.update_layout(height=260, margin=dict(t=30, b=10))
        st.plotly_chart(fig)

elif page == "Opportunity Overview":
    st.header("Opportunity Overview")
    facts = FACTS + [("Estimated value", f"{usd_m(PR['five'])} (our price build)"),
                     ("Current stage / score", f"{META['gate_name']} / {TOTAL:.0f} ({REC})")]
    cols = st.columns(2)
    for n, (k, v) in enumerate(facts):
        cols[n % 2].markdown(md(f"**{k}:** {v}"))
    st.subheader("Procurement and gate schedule")
    st.plotly_chart(gantt(F["Schedule"], as_of))

elif page == "C-Suite BLUF":
    st.header("C-Suite BLUF / Readout")
    bluf()
    left, right = st.columns([1, 2])
    with left:
        st.plotly_chart(gauge(TOTAL))
        st.markdown(f"**Result:** {tag(REC)}  \nGo ≥ 70 · Review 50-69 · No-Go < 50")
    with right:
        fig = px.bar(SC.sort_values("Weighted pts"), x="Weighted pts", y="Criterion", orientation="h",
                     color_discrete_sequence=["#13A89E"], text_auto=".1f")
        fig.update_layout(height=320, margin=dict(t=20, b=10), yaxis_title=None)
        st.plotly_chart(fig)
    st.caption("Change weights in the sidebar under 'What-if: scorecard weights'.")
    st.dataframe(SC[["Criterion", "Weight", "Score", "Weighted pts", "Rationale"]], hide_index=True,
                 column_config={"Weighted pts": st.column_config.NumberColumn(format="%.1f")})

elif page == "Pricing":
    st.header("Pricing - Rates vs. Four Competitors")
    c = st.columns(4)
    kpi(c[0], "Our base-year price", usd(PR["base"]), f"Labor {usd(PR['our'])} + ODC {usd(ODC)}")
    kpi(c[1], "vs. competitor average", pct(PR["vs_avg"]), f"Avg labor {usd(PR['avg'])}")
    kpi(c[2], "vs. incumbent", pct(PR["vs_inc"]), f"{INCUMBENT} labor {usd(PR['comp'][INCUMBENT])}")
    kpi(c[3], "vs. low bidder", pct(PR["vs_low"]), f"{PR['low']} labor {usd(PR['comp'][PR['low']])}")

    long = PR["df"].rename(columns={"Our rate": "Our company"}).melt(
        id_vars="LCAT", value_vars=["Our company", *COMPETITORS], var_name="Bidder", value_name="Rate")
    fig = px.bar(long, x="LCAT", y="Rate", color="Bidder", barmode="group", color_discrete_sequence=COLORS)
    fig.update_layout(height=400, yaxis_tickprefix="$", xaxis_title=None, legend_title=None, margin=dict(t=20))
    st.subheader("Burdened hourly rate by labor category")
    st.plotly_chart(fig)

    show = PR["df"][["LCAT", "Hours", "Our rate", *COMPETITORS, "Comp avg", "Delta vs avg", "Position", "Rate source"]].copy()
    show["Delta vs avg"] = show["Delta vs avg"] * 100
    show["Position"] = show["Position"].map(tag)
    money = {c: st.column_config.NumberColumn(c, format="$%.2f") for c in ["Our rate", *COMPETITORS, "Comp avg"]}
    st.subheader("Rate comparison")
    st.caption("Change 'our rates' in the sidebar to model scenarios.")
    st.dataframe(show, hide_index=True, column_config={
        **money, "Hours": st.column_config.NumberColumn(format="%d"),
        "Delta vs avg": st.column_config.NumberColumn("Δ vs avg", format="%+.1f%%")})

    ptw = pd.DataFrame({"Bidder": ["Our company", *COMPETITORS], "Base-year labor": [PR["our"], *PR["comp"].values()]})
    ptw["Base-year total"] = ptw["Base-year labor"] + ODC
    ptw["Our price vs. bidder"] = [None] + [(PR["our"] / v - 1) * 100 for v in PR["comp"].values()]
    fig = px.bar(ptw, x="Bidder", y="Base-year total", color="Bidder", color_discrete_sequence=COLORS, text_auto=".3s")
    fig.add_hline(y=PR["avg"] + ODC, line_dash="dot", annotation_text="Competitor average")
    fig.update_layout(height=360, showlegend=False, yaxis_tickprefix="$", margin=dict(t=20))
    st.subheader("Base-year price build vs. competitors")
    st.plotly_chart(fig)
    st.dataframe(ptw, hide_index=True, column_config={
        "Base-year labor": st.column_config.NumberColumn(format="$%d"),
        "Base-year total": st.column_config.NumberColumn(format="$%d"),
        "Our price vs. bidder": st.column_config.NumberColumn(format="%+.1f%%")})
    st.caption(md(f"Competitor totals apply each competitor's mock rates to our hours plus the same {usd(ODC)} ODC. "
                  f"Our {YEARS}-year value at {ESCALATION:.0%} escalation: {usd(PR['five'])}."))

elif page == "Competitive Intel / Black Hat":
    st.header("Competitive Intel - Black Hat")
    comp = F["Competitors"].copy()
    comp["Their labor vs. ours"] = [(PR["comp"][k] / PR["our"] - 1) * 100 for k in comp["Rate key"]]
    comp["Threat"] = comp["Threat"].map(tag)
    st.dataframe(comp.drop(columns="Rate key"), hide_index=True,
                 column_config={"Their labor vs. ours": st.column_config.NumberColumn(format="%+.1f%%")})
    st.subheader("Contract vehicle award rankings (3-year, mock)")
    left, right = st.columns([3, 2])
    veh = F["Vehicle"]
    fig = px.bar(veh.sort_values("Obligated ($M)"), x="Obligated ($M)", y="Awardee", orientation="h", text_auto=True,
                 color=veh.sort_values("Obligated ($M)")["Awardee"].eq("Our company").map({True: "Us", False: "Competitor"}),
                 color_discrete_map={"Us": "#13A89E", "Competitor": "#8D99AE"})
    fig.update_layout(height=300, showlegend=False, yaxis_title=None, margin=dict(t=20))
    left.plotly_chart(fig)
    right.dataframe(veh, hide_index=True)
    st.subheader(f"Black hat SWOT - {SWOT['subject']}")
    quads = [("Strengths", "success"), ("Weaknesses", "error"), ("Opportunities", "info"), ("Threats", "warning")]
    cols = st.columns(2)
    for n, (name, kind) in enumerate(quads):
        getattr(cols[n % 2], kind)(f"**{name}**\n\n" + "\n".join(f"- {x}" for x in SWOT[name]))

elif page == "Capture Strategy / STW":
    st.header("Capture Strategy and Solution to Win (STW)")
    themes = F["Themes"]
    cols = st.columns(min(3, len(themes)) or 1)
    for n, (_, t) in enumerate(themes.iterrows()):
        with cols[n % len(cols)].container(border=True):
            ready = "At risk" if any(w in str(t["Proof"]) for w in ["MOCK", "needed"]) else "Complete"
            st.markdown(md(f"#### {t['Theme']}\n*Hot button: {t['Hot button']}*\n\n"
                           f"**Feature:** {t['Feature']}  \n**Benefit:** {t['Benefit']}  \n"
                           f"**Proof:** {t['Proof']}  \n**Proof status:** {tag(ready)}"))
    st.subheader("Discriminators and ghosting")
    st.dataframe(F["Ghost"], hide_index=True)

elif page == "Risk & Mitigation":
    st.header("Risk and Mitigation")
    top = RK[RK["Status"] != "Closed"].head(1)
    if not top.empty:
        r = top.iloc[0]
        st.warning(f"**Biggest risk: {r['Risk']} (score {r['Score']}/25).** {r['Mitigation']}. "
                   f"Owner: {r['Owner']}, due {pd.to_datetime(r['Due']):%d %b %Y}.", icon="⚠️")
    left, right = st.columns([2, 3])
    left.plotly_chart(risk_heatmap(RK))
    show = RK.copy()
    show["Status"] = show["Status"].map(tag) + " " + show["Flag"].map(tag)
    right.dataframe(show[["ID", "Risk", "Likelihood", "Impact", "Score", "Mitigation", "Owner", "Due", "Status"]],
                    hide_index=True)

elif page == "Gate Checklist":
    st.header("Gate Checklist - Second-Opinion Challenger")
    c = st.columns(3)
    for col, k in zip(c, ["Complete", "At risk", "Gap"]):
        kpi(col, k, f"{CK_COUNTS[k]} of {len(CK)}")
    show = CK.copy()
    show["Evidence"] = show["Evidence"].replace("", "None linked")
    show["Challenger check"] = show["Challenger check"].map(tag)
    show["Status"] = show["Status"].map(tag)
    st.dataframe(show, hide_index=True)
    st.caption("Challenger check: an item marked Complete with no linked evidence is flagged as a gap.")

elif page == "Compliance Shred":
    st.header("Compliance Shred - Three-Row Seed")
    st.info("These manually built rows show the AI the expected format and level of detail. The AI then writes its "
            "own instructions for building the full matrix. Each row is one requirement at the lowest deliverable level.")
    sh = F["Shred"].copy()
    sh["Volume / owner"] = sh["Volume / owner"].fillna("")
    sh["IF/THEN check"] = ["Unassigned shall/must" if t in ("shall", "must") and not o else "OK"
                           for t, o in zip(sh["Trigger"], sh["Volume / owner"])]
    c = st.columns(3)
    kpi(c[0], "Requirements", str(len(sh)))
    kpi(c[1], "Shall / must", str(int(sh["Trigger"].isin(["shall", "must"]).sum())))
    kpi(c[2], "Unassigned", str(int((sh["IF/THEN check"] != "OK").sum())))
    sh["Status"] = sh["Status"].map(tag)
    st.dataframe(sh, hide_index=True)

elif page == "Actions":
    st.header("Next Actions")
    act = F["Actions"].copy()
    due = pd.to_datetime(act["Due"]).dt.date
    act["Days left"] = [(d - as_of).days for d in due]
    act["Status"] = ["Overdue" if d < as_of and s != "Done" else s for d, s in zip(due, act["Status"])]
    act["Status"] = act["Status"].map(tag)
    st.dataframe(act.sort_values("Days left"), hide_index=True)

elif page == "Data":
    st.header("Data - Excel round trip")
    st.markdown("Download the current data, including your what-if rates and weights, as a workbook with one "
                "tab per dataset. Edit it in Excel and upload it back. Keep the tab names and column headers unchanged.")
    export = {**F, "Rates": rates, "Scorecard": score_in}
    st.download_button("⬇️ Download workbook", to_excel(export), "ECOS_Capture_Workbook.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    up = st.file_uploader("Upload an edited workbook (.xlsx)", type="xlsx")
    if up is not None and st.session_state.get("loaded") != (up.name, up.size):
        sheets = pd.read_excel(up, sheet_name=None)
        loaded, rejected = [], []
        for name, df in sheets.items():
            if name in REQUIRED_COLUMNS:
                missing = [c for c in REQUIRED_COLUMNS[name] if c not in df.columns]
                if missing:
                    rejected.append(f"{name} (missing: {', '.join(missing)})")
                else:
                    F[name] = df
                    loaded.append(name)
        st.session_state.loaded = (up.name, up.size)
        st.session_state.upload_msg = (loaded, rejected)
        reset_whatif()
        st.rerun()
    if "upload_msg" in st.session_state:
        loaded, rejected = st.session_state.upload_msg
        if loaded:
            st.success("Loaded tabs: " + ", ".join(loaded))
        if rejected:
            st.error("Rejected tabs: " + "; ".join(rejected))
    if st.button("Restore mock data"):
        st.session_state.frames = default_frames()
        st.session_state.pop("upload_msg", None)
        st.session_state.pop("loaded", None)
        reset_whatif()
        st.rerun()
    st.caption(f"Expected tabs: {', '.join(REQUIRED_COLUMNS)}")
