from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///database/mydb.db")

def run_query(sql_query):
    with engine.connect() as conn:
        result = conn.execute(text(sql_query))
        return result.fetchall()


def get_schema():
    return """
Tables:

customers(customer_id, name, email, phone, plan_type, created_at, status)
tickets(ticket_id, customer_id, issue_type, priority, status, created_at, resolved_at, assigned_to)
incidents(incident_id, severity, service, description, status, created_at, resolved_at, owner)
sla_tracking(record_id, entity_type, entity_id, priority_or_severity, response_time_minutes, resolution_time_minutes, sla_breached)
"""