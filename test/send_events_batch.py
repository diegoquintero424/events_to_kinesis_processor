import boto3
import json
import datetime as dt
import logging
from botocore.exceptions import ClientError

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def send_events():
    client = boto3.client("events")

    # Configuración fija (puedes modificar aquí)
    bus_name = "events-firehose-demo-custom-bus"
    source = "ev.demo"
    detail_type = "test-event"
    start, end = 1, 10  # rango de eventos

    entries = []
    for i in range(start, end + 1):
        detail = {
            "customerId": i,
            "country": "co",
            "message": f"Este es el evento número {i}",
            "fecha": dt.datetime.now().isoformat(),
            "type": "batch"
        }

        entries.append({
            "EventBusName": bus_name,
            "Source": source,
            "DetailType": detail_type,
            "Detail": json.dumps(detail)
        })

    try:
        response = client.put_events(Entries=entries)
        failed = response.get("FailedEntryCount", 0)

        if failed > 0:
            logging.error(f" Algunos eventos fallaron: {response}")
        else:
            logging.info(f" {len(entries)} eventos enviados exitosamente a EventBridge bus '{bus_name}'")

    except ClientError as e:
        logging.error(f"Error enviando eventos: {e}")
        raise


if __name__ == "__main__":
    send_events()

