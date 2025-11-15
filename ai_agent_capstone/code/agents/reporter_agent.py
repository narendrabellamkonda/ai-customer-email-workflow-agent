from tools.db import DB

DB_CONN = DB('agent_demo.db')

def generate_report():
    counts = DB_CONN.get_daily_summary()
    text = "Daily Summary:\n"
    for k, v in counts.items():
        text += f"{k}: {v}\n"
    return text
