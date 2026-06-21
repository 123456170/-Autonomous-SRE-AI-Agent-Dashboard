import streamlit as st
import random
from datetime import datetime, timedelta

st.set_page_config(page_title="SRE-AI Agent", layout="wide")

st.title("🛠️ Autonomous SRE-AI Agent Dashboard")
st.caption("Google SRE-inspired reliability automation simulator (SLOs, error budgets, chaos engineering, toil tracking)")

# ----------------------------
# MOCK SERVICES
# ----------------------------
services = {
    "Tier 1 - Payments API": {"slo": 99.95, "latency": 180},
    "Tier 2 - User Service": {"slo": 99.9, "latency": 420},
    "Tier 3 - Internal Tools": {"slo": 99.5, "latency": 1200},
}

service_name = st.sidebar.selectbox("Select Service", list(services.keys()))
service = services[service_name]

# ----------------------------
# SLO CALCULATION
# ----------------------------
st.subheader("📊 SLO Monitoring")

uptime = round(random.uniform(99.3, 99.99), 3)
error_rate = round(random.uniform(0.01, 1.2), 3)
p99_latency = random.randint(service["latency"] - 50, service["latency"] + 200)

col1, col2, col3 = st.columns(3)

col1.metric("Availability %", uptime, f"Target {service['slo']}%")
col2.metric("Error Rate %", error_rate)
col3.metric("P99 Latency (ms)", p99_latency)

# ----------------------------
# ERROR BUDGET
# ----------------------------
st.subheader("🔥 Error Budget")

slo = service["slo"]
budget_total_minutes = (1 - slo / 100) * 28 * 24 * 60
burn_rate = random.uniform(0.5, 6.0)
budget_remaining = max(0, budget_total_minutes * (1 - burn_rate / 10))

st.write(f"**Total Budget (28 days):** {budget_total_minutes:.2f} minutes")
st.write(f"**Burn Rate:** {burn_rate:.2f}x")

if burn_rate >= 5:
    st.error("🚨 FAST BURN: Page immediately (5x+ burn rate)")
elif burn_rate >= 2:
    st.warning("⚠️ Slow burn detected (investigate)")
else:
    st.success("✅ Burn rate healthy")

# ----------------------------
# CHAOS ENGINEERING SIMULATION
# ----------------------------
st.subheader("💥 Chaos Engineering Lab")

experiment = st.selectbox(
    "Choose Experiment",
    ["Pod Kill", "Network Latency Injection", "CPU Stress", "Dependency Failure"]
)

if st.button("Run Experiment (Staging Only)"):
    outcome = random.choice(["PASS", "FAIL"])
    st.write(f"**Experiment:** {experiment}")
    st.write(f"**Result:** {outcome}")

    if outcome == "FAIL":
        st.error("SLO breach detected — rollback triggered")
    else:
        st.success("System remained within SLO limits")

# ----------------------------
# TOIL TRACKING
# ----------------------------
st.subheader("⚙️ Toil Reduction Tracker")

toil_items = [
    "Manual deployment approval",
    "Certificate rotation",
    "Repetitive alert triage",
    "Weekly reporting",
]

for item in toil_items:
    hours = random.randint(5, 40)
    st.write(f"• {item} → ~{hours} hrs/month")

st.info("Automation potential detected: 2–3 high ROI tasks")

# ----------------------------
# RELIABILITY REPORT
# ----------------------------
st.subheader("📈 Weekly Reliability Report")

incident_count = random.randint(0, 8)
mttr = random.randint(5, 120)

st.write(f"- Incidents: {incident_count}")
st.write(f"- MTTR: {mttr} minutes")
st.write(f"- Trend: {'Improving' if incident_count < 3 else 'Degrading'}")

st.success("Top Recommendation: Automate alert deduplication pipeline")