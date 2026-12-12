import os
import sys
import streamlit as st
import streamlit.components.v1 as components

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ingestion"))

st.set_page_config(
    page_title="How It Works — ContractFit",
    page_icon="🟦",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={},
)

st.markdown("""
<style>
  [data-testid="collapsedControl"] { display: none; }
  section[data-testid="stSidebar"] { display: none; }
  .stMainBlockContainer, .block-container,
  div[data-testid="stAppViewBlockContainer"] { padding-top: 0 !important; }
  header[data-testid="stHeader"] { display: none !important; }
  #MainMenu { display: none !important; }
  footer { display: none !important; }
  [data-testid="stSidebarCollapsedControl"] { display: none !important; }

  .stButton > button[kind="primary"] {
    background-color: #1d4ed8 !important;
    border-color: #1d4ed8 !important;
    color: white !important;
  }
  .stButton > button[kind="primary"]:hover {
    background-color: #1e40af !important;
    border-color: #1e40af !important;
  }

  .tech-pill {
    display: inline-block;
    background: #f1f5f9;
    color: #334155;
    font-size: 13px;
    font-weight: 500;
    padding: 6px 14px;
    border-radius: 20px;
    margin: 4px;
  }
  .tech-category { font-size: 12px; font-weight: 700; color: #94a3b8; letter-spacing: 1px; text-transform: uppercase; margin: 20px 0 8px 0; }

  .pipeline-card {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 18px 0;
    border-bottom: 1px solid #e2e8f0;
  }
  .pipeline-card:last-child { border-bottom: none; }
  .step-num {
    min-width: 36px;
    height: 36px;
    background: #1d4ed8;
    color: white;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 15px;
    flex-shrink: 0;
  }
  .step-body { flex: 1; min-width: 0; }
  .step-body h4 { margin: 0 0 3px 0; font-size: 15px; font-weight: 700; color: #0f172a; }
  .step-body p  { margin: 0; font-size: 13px; color: #64748b; line-height: 1.4; }
  .step-icon { display:flex; gap:8px; align-items:center; flex-shrink:0; }
  .step-icon img { width:28px; height:28px; object-fit:contain; }

  .section-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #1d4ed8;
    margin-bottom: 8px;
  }
  .section-title {
    font-size: 28px;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 8px;
  }
  .section-sub {
    font-size: 15px;
    color: #64748b;
    margin-bottom: 36px;
  }

  .st-key-home_reset button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    min-height: 0 !important;
    height: 0 !important;
  }
  .st-key-home_reset button:hover,
  .st-key-home_reset button:focus,
  .st-key-home_reset button:active {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
  }
</style>
""", unsafe_allow_html=True)

# ── Nav ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#0f172a 0%,#1e3a5f 60%,#1d4ed8 100%);border-radius:12px;padding:11px 24px;margin-bottom:20px;
            display:flex;align-items:center;justify-content:space-between;">
  <a href="/" target="_self" style="text-decoration:none;font-size:19px;font-weight:800;letter-spacing:-0.3px;line-height:1;">
    <span style="color:white;">Contract</span><span style="color:#60a5fa;">Fit</span>
  </a>
  <span style="font-size:16px;color:rgba(255,255,255,0.7);font-weight:500;">Find contracts that fit your business</span>
</div>
""", unsafe_allow_html=True)

# ── Content ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Under the Hood</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">How Contract Fit Engine works</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">From raw SAM.gov data to a ranked, scored opportunity feed. Fully automated, weekly refresh.</div>', unsafe_allow_html=True)

try:
    from snowflake_conn import get_connection
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("USE WAREHOUSE COMPUTE_WH")
    cur.execute("SELECT COUNT(*) FROM GOVCONTRACT.AGENTS.AGENT_DECISIONS WHERE DECIDED_AT IS NOT NULL AND RESPONSE_DEADLINE >= CURRENT_DATE")
    opp_count = f"{cur.fetchone()[0]:,}"
    conn.close()
except Exception:
    opp_count = "1,300+"

s1, s2, s3 = st.columns(3)
s1.metric("Opportunities scored", opp_count)
s2.metric("Scoring dimensions", "5")
s3.metric("Pipeline refresh", "Weekly")

st.markdown("---")

c1, c2 = st.columns([1, 1])

with c1:
    st.markdown("#### Pipeline")
    st.markdown("""
    <div style="border:1px solid #e2e8f0;border-radius:12px;padding:0 20px;background:#fff;">
      <div class="pipeline-card">
        <div class="step-num">1</div>
        <div class="step-body">
          <h4>Ingest from SAM.gov</h4>
          <p>Apache Airflow pulls Solicitation, Presolicitation, Sources Sought, and Combined Synopsis opportunities weekly via the SAM.gov REST API. Raw JSON lands in Snowflake <code>RAW.STG_SAM_OPPORTUNITIES</code>.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/airflow.png" title="Apache Airflow"/>
          <img src="app/static/logos/snowflake.png" title="Snowflake"/>
        </div>
      </div>
      <div class="pipeline-card">
        <div class="step-num">2</div>
        <div class="step-body">
          <h4>Model with dbt</h4>
          <p>dbt builds <strong>dim_agency</strong>, <strong>dim_naics</strong>, <strong>fct_opportunities</strong>, and an incremental mart (<strong>mart_opportunity_features</strong>) that pre-joins NAICS-level market stats from USASpending.gov — median award, small biz win rate, vendor count.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/dbt.png" title="dbt"/>
          <img src="app/static/logos/snowflake.png" title="Snowflake"/>
        </div>
      </div>
      <div class="pipeline-card">
        <div class="step-num">3</div>
        <div class="step-body">
          <h4>Embed with Azure OpenAI</h4>
          <p>Each opportunity title + description is vectorized using <strong>text-embedding-3-small</strong> (1,536 dimensions) and stored in Snowflake. At score time, the user's company profile is embedded with the same model for cosine similarity.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/azure_cognitive.png" title="Azure OpenAI"/>
        </div>
      </div>
      <div class="pipeline-card">
        <div class="step-num">4</div>
        <div class="step-body">
          <h4>Index for search</h4>
          <p>Azure AI Search indexes all opportunities with their embeddings and structured fields (NAICS, agency, set-aside, deadline), enabling hybrid keyword + vector search across the full dataset.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/azuresearch.png" title="Azure AI Search"/>
        </div>
      </div>
      <div class="pipeline-card">
        <div class="step-num">5</div>
        <div class="step-body">
          <h4>Score for fit</h4>
          <p><strong>GPT-4o</strong> extracts your company profile from natural language. A Python engine computes <strong>FIT_SCORE (0–100)</strong> across 5 weighted dimensions with hard eligibility gates. Results are classified as PURSUE / WATCH / NO BID.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/azure_cognitive.png" title="Azure OpenAI"/>
          <img src="app/static/logos/python.png" title="Python"/>
        </div>
      </div>
      <div class="pipeline-card">
        <div class="step-num">6</div>
        <div class="step-body">
          <h4>Present in Streamlit</h4>
          <p>Streamlit displays ranked opportunities filtered by decision and score. Each result links to SAM.gov and can generate a <strong>GPT-4o</strong> fit explanation with risks and a recommended next step.</p>
        </div>
        <div class="step-icon">
          <img src="app/static/logos/streamlit.png" title="Streamlit"/>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("#### Scoring Model")
    st.markdown("""
    | Component | Weight | What it measures |
    |---|---|---|
    | Capability similarity | **35%** | Cosine similarity between opportunity and company profile embeddings |
    | Past performance | **25%** | NAICS code and past agency match |
    | Contract size fit | **15%** | Value within company's comfortable range |
    | Competition | **15%** | Small biz win rate + set-aside match |
    | Strategic alignment | **10%** | Keyword overlap with company focus |
    """)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Hard gates** cap scores for eligibility mismatches:")
    st.markdown("""
    - Set-aside mismatch → max score **40**
    - Clearance required → max score **50**
    - Contract 10× above max → max score **65**
    """)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Decision thresholds**")
    st.markdown("🟢 **PURSUE** — score ≥ 70  \n🟡 **WATCH** — score 50–69  \n🔴 **NO BID** — score < 50")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Roadmap: ML-based scoring**")
    st.markdown("Current rule-based weights will be replaced by an ML classifier trained on USASpending.gov award outcomes and user bid results.")
    st.markdown('<span class="tech-pill">XGBoost</span><span class="tech-pill">Feature store in Snowflake</span><span class="tech-pill">USASpending.gov</span>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('[View full scoring methodology →](https://gennadyvit.github.io/contract-fit-engine/scoring-model.html)')

st.markdown("---")
st.markdown("#### Tech Stack")

ts1, ts2, ts3 = st.columns(3)
with ts1:
    st.markdown('<div class="tech-category">Data & Pipeline</div>', unsafe_allow_html=True)
    st.markdown('<span class="tech-pill">Apache Airflow</span><span class="tech-pill">Snowflake</span><span class="tech-pill">dbt</span><span class="tech-pill">Python</span><span class="tech-pill">SAM.gov API</span>', unsafe_allow_html=True)
with ts2:
    st.markdown('<div class="tech-category">AI & Search</div>', unsafe_allow_html=True)
    st.markdown('<span class="tech-pill">Azure OpenAI GPT-4o</span><span class="tech-pill">text-embedding-3-small</span><span class="tech-pill">Azure AI Search</span><span class="tech-pill">RAG</span><span class="tech-pill">Function calling</span>', unsafe_allow_html=True)
with ts3:
    st.markdown('<div class="tech-category">Infrastructure</div>', unsafe_allow_html=True)
    st.markdown('<span class="tech-pill">Azure Container Apps</span><span class="tech-pill">Azure Container Registry</span><span class="tech-pill">Streamlit</span><span class="tech-pill">Docker</span>', unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)
if st.button("→ Try It Now", type="primary"):
    st.switch_page("app.py")
