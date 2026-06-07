import sys
from pathlib import Path

# Ensure the repository root is on sys.path when running as a script.
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
import plotly.express as px
import pandas as pd
from storage.db import read_from_db
from genai.chatbot import ask_groq

st.set_page_config(
    page_title="Sales AI Platform",
    page_icon="📊",
    layout="wide"
)

# ── Custom CSS for Rich & Premium Aesthetics ──────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

/* Apply custom Outfit font globally */
html, body, [class*="css"], .stMarkdown {
    font-family: 'Outfit', sans-serif !important;
}

/* Premium gradient metrics values */
div[data-testid="stMetricValue"] {
    font-size: 2.2rem !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #6366F1, #A855F7, #EC4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Metric labels */
div[data-testid="stMetricLabel"] {
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    color: #94A3B8 !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Metric Card Containers (Glassmorphic) */
div[data-testid="metric-container"] {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 20px 24px;
    box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.2);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Card hover micro-animations */
div[data-testid="metric-container"]:hover {
    transform: translateY(-4px);
    border-color: rgba(99, 102, 241, 0.5);
    background: rgba(255, 255, 255, 0.06);
    box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.2);
}

/* Customize dividers */
hr {
    border-color: rgba(255, 255, 255, 0.1) !important;
    margin: 2rem 0 !important;
}

/* Custom styled chat bubble */
.chat-response-box {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08), rgba(168, 85, 247, 0.08));
    border-left: 4px solid #6366F1;
    border-radius: 10px;
    padding: 20px;
    margin-top: 15px;
    font-size: 1.05rem;
    line-height: 1.6;
    color: #E2E8F0;
    box-shadow: inset 0 1px 1px 0 rgba(255, 255, 255, 0.05);
}
</style>
""", unsafe_allow_html=True)

# ── Title Header ──────────────────────────────────────────────────────────
st.markdown("""
<div style="background: linear-gradient(135deg, #1E1B4B, #0F172A); padding: 30px; border-radius: 16px; margin-bottom: 30px; border: 1px solid rgba(99, 102, 241, 0.15)">
    <h1 style="margin: 0; color: #FFFFFF; font-weight: 700; font-size: 2.5rem; letter-spacing: -0.02em;">📊 Sales AI Platform</h1>
    <p style="margin: 5px 0 0 0; color: #94A3B8; font-size: 1.1rem;">Enterprise Insights powered by Groq Llama-3.3 + Local DB Engine</p>
</div>
""", unsafe_allow_html=True)

def load_data():
    return read_from_db("sales_data")

df = load_data()

# ── KPI Row ───────────────────────────────────────────────────────────────
st.subheader("📌 Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

total_orders = len(df)
total_revenue = df['revenue'].sum() if total_orders > 0 else 0
avg_order = df['revenue'].mean() if total_orders > 0 else 0
total_customers = df['customer_id'].nunique() if total_orders > 0 else 0

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Total Revenue", f"${total_revenue:,.2f}")
col3.metric("Avg Order Value", f"${avg_order:,.2f}")
col4.metric("Total Customers", f"{total_customers:,}")

st.divider()

# ── Charts ────────────────────────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📈 Monthly Revenue Trend")
    if total_orders > 0:
        monthly = df.groupby('order_month')['revenue'].sum().reset_index()
        fig1 = px.line(monthly, x='order_month', y='revenue', markers=True)
        fig1.update_traces(line_color='#6366F1', line_width=3, marker=dict(size=8, color='#A855F7', symbol='circle'))
        fig1.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title='Month'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title='Revenue ($)'),
            font=dict(color='#94A3B8'),
            margin=dict(l=20, r=20, t=30, b=20)
        )
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("No data available to display revenue trend.")

with col_b:
    st.subheader("🗺️ Revenue by Customer State")
    # Filter out empty state keys
    state_df = df[df['customer_state'].notnull() & (df['customer_state'] != '')] if total_orders > 0 else pd.DataFrame()
    if not state_df.empty:
        state = state_df.groupby('customer_state')['revenue'].sum().reset_index()
        state = state.sort_values('revenue', ascending=False).head(10)
        fig2 = px.bar(
            state, 
            x='customer_state', 
            y='revenue', 
            color='revenue',
            color_continuous_scale=['#6366F1', '#A855F7', '#EC4899'],
            labels={'customer_state': 'State', 'revenue': 'Revenue ($)'}
        )
        fig2.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)'),
            coloraxis_showscale=False,
            font=dict(color='#94A3B8'),
            margin=dict(l=20, r=20, t=30, b=20)
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No state location data available to display state-level distribution.")

st.divider()

# ── Groq AI Chatbot ───────────────────────────────────────────────────────
st.subheader("🤖 Ask AI About Your Sales Data")
st.caption("Powered by Groq Llama-3.3-70B (Falls back to local analysis if offline)")

question = st.text_input(
    "Type your query here:",
    placeholder="e.g. What is the average order value?"
)

if question:
    with st.spinner("🤖 Analyzing dataset and thinking..."):
        answer = ask_groq(question)
    
    # Render with custom styled bubble
    st.markdown(f'<div class="chat-response-box">💡 <b>AI Insight:</b><br>{answer}</div>', unsafe_allow_html=True)