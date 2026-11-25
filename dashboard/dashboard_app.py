
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DriveCrypt Dashboard",
    page_icon="🔐",
    layout="wide"
)


# --------------------------------------------------
# COLOUR CONFIGURATION
# --------------------------------------------------

COLORS = {
    "AES-256-GCM": "#2563EB",
    "ChaCha20-Poly1305": "#F59E0B",
    "ECDSA": "#9333EA",
    "Accepted": "#16A34A",
    "REJECTED": "#DC2626",
    "LOW": "#16A34A",
    "MEDIUM": "#2563EB",
    "HIGH": "#DC2626",
    "CRITICAL": "#F59E0B",
    "Sequential": "#92400E",
    "Concurrent": "#16A34A",
    "Fixed AES": "#2563EB",
    "Weighted only": "#F59E0B",
    "Weighted + dynamic switching": "#9333EA"
}

CHART_COLORS = [
    "#16A34A",
    "#DC2626",
    "#2563EB",
    "#F59E0B",
    "#FFFFFF",
    "#92400E",
    "#9333EA",
    "#06B6D4"
]


def style_chart(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#F8FAFC",
        font=dict(color="#1F2937", size=13),
        title_font=dict(color="#1D4ED8", size=18),
        legend_title_font=dict(color="#1F2937"),
        margin=dict(l=30, r=30, t=60, b=30)
    )
    return fig


# --------------------------------------------------
# CUSTOM DASHBOARD DESIGN - LIGHT THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #FFFFFF;
    color: #1F2937;
}

section[data-testid="stSidebar"] {
    background: #F1F5F9;
}

h1, h2, h3 {
    color: #1D4ED8 !important;
}

.stMetric {
    background: #F8FAFC;
    padding: 16px;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
}

.stMetric label {
    color: #475569 !important;
}

.stMetric [data-testid="stMetricValue"] {
    color: #1E293B;
}

.stButton > button {
    background: #2563EB;
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #CBD5E1;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("🔐 DriveCrypt | V2I Security Monitoring")

st.caption(
    "Intelligent cryptographic orchestration for "
    "multi-vehicle autonomous communication"
)

st.divider()


# --------------------------------------------------
# VEHICLE SIMULATION
# --------------------------------------------------

st.header("🚗 Vehicle Communication Simulation")

vehicle_count = st.sidebar.slider(
    "Number of vehicles", 1, 5, 5
)

cycles = st.sidebar.slider(
    "Simulation cycles", 1, 10, 2
)

if "drivecrypt_results" not in st.session_state:
    st.session_state.drivecrypt_results = []

if st.button("▶ Run Simulation", type="primary"):

    engine = app.DriveCryptApp(total_vehicles=vehicle_count)
    collected = []

    for cycle in range(cycles):

        threat = "LOW" if cycle % 2 == 0 else "HIGH"

        for message in engine.simulator.generate_messages():

            result = engine.process_message(
                message,
                threat_level=threat
            )

            collected.append({
                "Cycle": cycle + 1,
                "Vehicle": result["vehicle_id"],
                "Message Type": result["message_type"],
                "Priority": result["priority"],
                "Algorithm": result["algorithm"],
                "Status": result["status"],
                "Switch": result["switch"]["switched"],
                "Switch Reason": result["switch"]["reason"]
            })

    st.session_state.drivecrypt_results = collected


# --------------------------------------------------
# SIMULATION RESULTS
# --------------------------------------------------

rows = st.session_state.drivecrypt_results

if rows:

    df = pd.DataFrame(rows)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Messages Processed", len(df))

    c2.metric(
        "Accepted",
        int((df["Status"] == "ACCEPTED").sum())
    )

    c3.metric(
        "Vehicles",
        df["Vehicle"].nunique()
    )

    c4.metric(
        "Suite Switches",
        int(df["Switch"].sum())
    )

    st.subheader("📋 Communication Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    left, right = st.columns(2)

    # --------------------------------------------------
    # CRYPTOGRAPHIC ALGORITHM USAGE
    # --------------------------------------------------

    with left:

        st.subheader("Cryptographic Algorithm Usage")

        counts = (
            df["Algorithm"]
            .value_counts()
            .rename_axis("Algorithm")
            .reset_index(name="Messages")
        )

        fig = px.bar(
            counts,
            x="Algorithm",
            y="Messages",
            color="Algorithm",
            color_discrete_map=COLORS,
            title="Selected Cryptographic Suites"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # MESSAGE PRIORITY DISTRIBUTION
    # --------------------------------------------------

    with right:

        st.subheader("Message Priority Distribution")

        priorities = (
            df["Priority"]
            .value_counts()
            .rename_axis("Priority")
            .reset_index(name="Messages")
        )

        fig = px.pie(
            priorities,
            names="Priority",
            values="Messages",
            color="Priority",
            color_discrete_map=COLORS,
            title="Message Priority Distribution"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # VEHICLE-WISE COMMUNICATION
    # --------------------------------------------------

    st.subheader("Vehicle-wise Communication")

    vehicle_counts = (
        df.groupby(["Vehicle", "Status"])
        .size()
        .reset_index(name="Messages")
    )

    fig = px.bar(
        vehicle_counts,
        x="Vehicle",
        y="Messages",
        color="Status",
        color_discrete_map=COLORS,
        barmode="group",
        title="Communication Status by Vehicle"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # --------------------------------------------------
    # CRYPTOGRAPHIC SWITCHING HISTORY
    # --------------------------------------------------

    st.subheader("🔄 Cryptographic Switching History")

    st.dataframe(
        df.loc[
            df["Switch"],
            ["Cycle", "Vehicle", "Algorithm", "Switch Reason"]
        ],
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # DOWNLOAD SIMULATION RESULTS
    # --------------------------------------------------

    st.download_button(
        "Download Simulation Results",
        df.to_csv(index=False),
        "drivecrypt_results.csv",
        "text/csv"
    )

else:

    st.info(
        "Choose simulation settings and click Run Simulation."
    )


# --------------------------------------------------
# SECURITY ATTACK SIMULATION
# --------------------------------------------------

st.divider()

st.header("🛡️ Security Attack Simulation & Risk Monitoring")

st.caption(
    "Controlled synthetic attack tests. "
    "Results validate configured detector rules."
)

if st.button("🔍 Run Security Attack Tests"):

    from dashboard.security_monitor import run_security_checks

    security_df = run_security_checks()

    st.session_state.security_results = (
        security_df.to_dict(orient="records")
    )


# --------------------------------------------------
# SECURITY ATTACK RESULTS
# --------------------------------------------------

if (
    "security_results" in st.session_state
    and st.session_state.security_results
):

    security_df = pd.DataFrame(
        st.session_state.security_results
    )

    detected_count = int(security_df["Detected"].sum())
    total_attacks = len(security_df)

    high_risk_count = int(
        (security_df["Risk Level"] == "HIGH").sum()
    )

    sc1, sc2, sc3 = st.columns(3)

    sc1.metric(
        "Attack Scenarios",
        total_attacks
    )

    sc2.metric(
        "Attacks Detected",
        f"{detected_count}/{total_attacks}"
    )

    sc3.metric(
        "High Risk Scenarios",
        high_risk_count
    )

    st.subheader("Attack Detection Results")

    st.dataframe(
        security_df,
        use_container_width=True,
        hide_index=True
    )

    sl, sr = st.columns(2)

    # --------------------------------------------------
    # RISK SCORE BY ATTACK
    # --------------------------------------------------

    with sl:

        fig = px.bar(
            security_df,
            x="Attack",
            y="Risk Score",
            color="Risk Level",
            color_discrete_map=COLORS,
            title="Risk Score by Attack Type"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # RISK LEVEL DISTRIBUTION
    # --------------------------------------------------

    with sr:

        risk_counts = (
            security_df["Risk Level"]
            .value_counts()
            .rename_axis("Risk Level")
            .reset_index(name="Scenarios")
        )

        fig = px.pie(
            risk_counts,
            names="Risk Level",
            values="Scenarios",
            color="Risk Level",
            color_discrete_map=COLORS,
            title="Risk Level Distribution"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # DOWNLOAD SECURITY RESULTS
    # --------------------------------------------------

    st.download_button(
        "Download Security Results",
        security_df.to_csv(index=False),
        "drivecrypt_security_results.csv",
        "text/csv"
    )

else:

    st.info(
        "Click Run Security Attack Tests to generate attack results."
    )


# --------------------------------------------------
# CRYPTOGRAPHIC ALGORITHM PERFORMANCE
# --------------------------------------------------

st.divider()

st.header("📊 Cryptographic Algorithm Performance")

if Path("algorithm_comparison_results.csv").exists():

    alg = pd.read_csv("algorithm_comparison_results.csv")

    st.dataframe(
        alg,
        use_container_width=True,
        hide_index=True
    )

    a, b = st.columns(2)

    # --------------------------------------------------
    # ENCRYPTION LATENCY
    # --------------------------------------------------

    with a:

        fig = px.bar(
            alg,
            x="Algorithm",
            y="Latency_ms",
            color="Algorithm",
            color_discrete_map=COLORS,
            title="Encryption Latency (ms)"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # ALGORITHM THROUGHPUT
    # --------------------------------------------------

    with b:

        fig = px.bar(
            alg,
            x="Algorithm",
            y="Throughput_msg_sec",
            color="Algorithm",
            color_discrete_map=COLORS,
            title="Algorithm Throughput"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # CPU UTILIZATION
    # --------------------------------------------------

    fig = px.bar(
        alg,
        x="Algorithm",
        y="CPU_percent",
        color="Algorithm",
        color_discrete_map=COLORS,
        title="CPU Utilization Comparison"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# --------------------------------------------------
# SEQUENTIAL VS CONCURRENT COMPARISON
# --------------------------------------------------

st.divider()

st.header("⚡ Sequential vs Concurrent Processing")

if Path("concurrent_benchmark.csv").exists():

    conc = pd.read_csv("concurrent_benchmark.csv")

    st.dataframe(
        conc,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # THROUGHPUT COMPARISON
    # --------------------------------------------------

    fig = px.line(
        conc,
        x="Vehicles",
        y="Throughput_msg_sec",
        color="Mode",
        color_discrete_map=COLORS,
        markers=True,
        title="Throughput by Vehicle Count"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # --------------------------------------------------
    # PROCESSING TIME COMPARISON
    # --------------------------------------------------

    fig = px.bar(
        conc,
        x="Vehicles",
        y="Elapsed_seconds",
        color="Mode",
        color_discrete_map=COLORS,
        barmode="group",
        title="Processing Time Comparison"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # --------------------------------------------------
    # DOWNLOAD CONCURRENCY RESULTS
    # --------------------------------------------------

    st.download_button(
        "Download Concurrency Results",
        conc.to_csv(index=False),
        "concurrent_benchmark.csv",
        "text/csv"
    )


# --------------------------------------------------
# SECURITY STRATEGY COMPARISON
# --------------------------------------------------

st.divider()

st.header("🔐 Security Strategy Comparison")

if Path("security_strategy_comparison.csv").exists():

    strategy = pd.read_csv(
        "security_strategy_comparison.csv"
    )

    st.dataframe(
        strategy,
        use_container_width=True,
        hide_index=True
    )

    x, y = st.columns(2)

    # --------------------------------------------------
    # SECURITY STRATEGY THROUGHPUT
    # --------------------------------------------------

    with x:

        fig = px.bar(
            strategy,
            x="Strategy",
            y="Throughput_msg_sec",
            color="Strategy",
            color_discrete_map=COLORS,
            title="Security Strategy Throughput"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # SECURITY STRATEGY LATENCY
    # --------------------------------------------------

    with y:

        fig = px.bar(
            strategy,
            x="Strategy",
            y="Latency_ms",
            color="Strategy",
            color_discrete_map=COLORS,
            title="Security Strategy Latency"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # --------------------------------------------------
    # DOWNLOAD STRATEGY RESULTS
    # --------------------------------------------------

    st.download_button(
        "Download Strategy Comparison",
        strategy.to_csv(index=False),
        "security_strategy_comparison.csv",
        "text/csv"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "DriveCrypt | Simulation-Based V2I Cybersecurity Research "
    "| Synthetic data only | Experimental results"
)
