import streamlit as st
import pandas as pd
import numpy as np
import json
from datetime import datetime
import openai
from pyngrok import ngrok

# Set your ngrok authtoken
ngrok.set_auth_token("31h9QlfqkXPOH5vn2qWv21WOBSR_52Lb7JnmVK5C17jZEChpr")

# Open a public tunnel on port 8501 (Streamlit default)
public_url = ngrok.connect(8501)
print("🌍 Streamlit app will be publicly available at:", public_url)


# ----------------- OpenAI API Setup -----------------
openai.api_key = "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"

# ----------------- Page Setup -----------------
st.set_page_config(page_title="AI Money Mentor", page_icon="💰", layout="wide")

# ----------------- Custom Styling -----------------
st.markdown("""
<style>
.main-title { font-size: 36px; color: #1E88E5; font-weight: bold; }
.card { padding: 15px; border-radius: 12px; background-color: #f8f9fa; box-shadow: 2px 2px 6px rgba(0,0,0,0.1); text-align: center; }
.metric-value { font-size: 22px; font-weight: bold; color: #2E7D32; }
</style>
""", unsafe_allow_html=True)

# ----------------- Title -----------------
st.markdown('<p class="main-title">💰 AI Money Mentor Dashboard</p>', unsafe_allow_html=True)
st.caption("Your personal financial assistant — Track. Save. Grow.")

# ----------------- Sidebar -----------------
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3313/3313897.png", width=120)
st.sidebar.header("🚀 Quick Setup")

use_sample = st.sidebar.toggle("Load sample data", value=True)
income_guess = st.sidebar.number_input("Monthly income (₹)", value=20000, step=1000)
goal_name = st.sidebar.text_input("Goal", value="Emergency Fund (3 months)")
goal_target = st.sidebar.number_input("Goal amount (₹)", value=60000, step=1000)

st.sidebar.header("🎯 Budget Allocation")
default_alloc = {
    "Groceries": 0.15, "Food & Dining": 0.07, "Transport": 0.06,
    "Shopping": 0.07, "Bills & Utilities": 0.15, "Entertainment": 0.04,
    "Health": 0.05, "Education": 0.05, "Other": 0.06
}
alloc_text = st.sidebar.text_area("Budget % (JSON)", value=json.dumps(default_alloc, indent=2))
try:
    budgets = json.loads(alloc_text)
except Exception as e:
    st.sidebar.error(f"Invalid JSON: {e}")
    budgets = default_alloc

# ----------------- Tabs -----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Dashboard", "💡 Tips", "🎯 Goals", "⏰ Reminders", "🤖 AI Assistant"])

# ----------------- Dashboard Tab -----------------
with tab1:
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown('<div class="card"><p>Month</p><p class="metric-value">2025-08</p></div>', unsafe_allow_html=True)
    with c2: st.markdown(f'<div class="card"><p>Income</p><p class="metric-value">₹{income_guess:,.0f}</p></div>', unsafe_allow_html=True)
    with c3: st.markdown('<div class="card"><p>Expenses</p><p class="metric-value">₹14,000</p></div>', unsafe_allow_html=True)
    with c4: st.markdown('<div class="card"><p>Saving Rate</p><p class="metric-value">30% (A)</p></div>', unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("📌 Spending Breakdown")
    st.bar_chart(pd.DataFrame({"Groceries": [5000], "Transport": [3000], "Food & Dining": [2500], "Bills": [3500]}).T)

    st.subheader("📌 Budget vs Actual")
    st.dataframe(pd.DataFrame({
        "Budget (₹)": [5000, 2000, 1500],
        "Actual (₹)": [5200, 2500, 1200]
    }, index=["Groceries", "Food & Dining", "Transport"]))

# ----------------- Tips Tab -----------------
with tab2:
    st.subheader("💡 Personalized Tips")
    st.info("- Apply the 50-30-20 rule.\n- Reduce food delivery orders.\n- Explore ride sharing options.\n- Cancel unused subscriptions.")

# ----------------- Goals Tab -----------------
with tab3:
    st.subheader("🎯 Goal Progress")
    st.progress(0.4)
    st.write(f"Goal: *{goal_name}* (₹{goal_target:,.0f})")
    st.write("Current savings: ₹24,000 — Approx *3 months left*")

# ----------------- Reminders Tab -----------------
with tab4:
    st.subheader("⏰ Smart Reminders")
    st.success("✔ Auto-transfer to savings every 1st")
    st.warning("⚠ Review expenses every Sunday")
    st.info("ℹ Enable autopay for bills to avoid penalties")

# ----------------- Local Fallback Assistant -----------------
def local_finance_assistant(question):
    q = question.lower()
    if "save" in q or "saving" in q:
        return "Try saving at least 20% of your income each month. Automate transfers to your savings account."
    elif "budget" in q:
        return "Use the 50-30-20 rule: 50% needs, 30% wants, 20% savings."
    elif "debt" in q:
        return "Prioritize paying high-interest debts first. Use the avalanche or snowball method."
    elif "investment" in q:
        return "Diversify: consider index funds, SIPs, or ETFs for long-term growth."
    elif "food" in q or "dining" in q:
        return "Limit ordering food delivery. Cook at home and plan meals weekly."
    elif "transport" in q:
        return "Use public transport, carpool, or monthly passes to save on transport costs."
    else:
        return "Maintain a monthly budget, track expenses, and try to save consistently."

# ----------------- AI Assistant Tab -----------------
with tab5:
    st.subheader("🤖 Ask AI Money Mentor")
    user_input = st.text_area("Type your question about finances, budgeting, or savings:")

    if st.button("Get Advice"):
        if user_input.strip() != "":
            # Attempt OpenAI GPT-3.5 first
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a friendly personal finance assistant. Provide actionable financial guidance."},
                        {"role": "user", "content": user_input}
                    ],
                    max_tokens=200
                )
                answer = response.choices[0].message['content']
                st.info(answer)
            except Exception:
                # Fallback to local assistant
                answer = local_finance_assistant(user_input)
                st.info(f"(Fallback) {answer}")
        else:
            st.warning("Please type a question.")

st.markdown("---")
st.caption("Prototype • Built with ❤ using Streamlit ")
