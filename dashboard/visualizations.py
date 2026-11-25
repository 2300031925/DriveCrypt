import plotly.express as px

def vehicle_chart(vehicle_data):
    return px.bar(vehicle_data, x="vehicle_id", y="message_count", title="Vehicle Message Activity")

def algorithm_chart(algorithm_data):
    return px.pie(algorithm_data, names="algorithm", values="count", title="Cryptographic Algorithm Usage")

def risk_chart(risk_data):
    return px.bar(risk_data, x="timestamp", y="risk_score", color="risk_level", title="Security Risk Monitoring")
