import boto3
import json
import datetime as dt
import random

# Cliente de EventBridge
client = boto3.client("events", region_name="us-east-1")

EVENT_BUS_NAME = "events-firehose-demo-custom-bus"

def build_event(event_id: int) -> dict:
    """Construye un evento con datos de prueba."""
    return {
        "Source": "ev.demo",
        "DetailType": "test-event",
        "EventBusName": EVENT_BUS_NAME,
        "Detail": json.dumps({
            "customerId": event_id,
            "country": "co",
            "message": f"Este es el evento número {event_id}",            
            "fecha": dt.datetime.now().isoformat(),
            "type": "one by one"
        }),
    }

def send_events_one_by_one(total: int = 10):
    """Envía eventos de uno en uno a EventBridge."""
    for i in range(1, total + 1):
        entry = build_event(i)
        response = client.put_events(Entries=[entry])
        print(f"Evento {i} enviado. Respuesta: {response['Entries'][0]}")

if __name__ == "__main__":
    # Cambia el número si quieres más eventos (ejemplo: 100)
    send_events_one_by_one(total=10)
