# Proyecto: EventBridge to Kinesis firehose to S3

Este proyecto es un **ejercicio de prueba** para implementar un flujo de datos utilizando **AWS EventBridge + Kinesis Data Firehose + S3**, desplegado con **Terraform**.  

El objetivo es recibir eventos en un **bus personalizado de EventBridge**, enviarlos a un **Kinesis Data Firehose** que utiliza **Dynamic Partitioning Keys**, y almacenarlos en **S3** con un path organizado según las particiones.

# Arquitectura del ejercicio
La siguiente imagen representa los componentes a desplegar.


![Arquitectura General](statics/arquitectura.png)

# Objetivo

Ilustrar la forma de crear un Kinesis Data Firehose utilizando **Dinamyc Partition** e implementando el processors con **MetadataExtraction**. Para ello, nos apoyamos en la entrega de eventos con EventBrigde y el almacenamiento de los mismos en S3, los cuales pueden ser consultados posteriormente con athena, para este caso solo se llega hasta la disposición del archivo en s3 y una validación directa del contenido. Para este despliegue se utiliza terraform con el fin de facilitar la creación y eliminación de los componentes.

# Conceptos
Para este ejercicio se utilizó **MetadataExtraction** pero hay otros tipos de processor utilizados, estos son:

* **MetadataExtraction**: Permite extraer metadatos de cada registro JSON antes de enviarlo al destino.
    Es especialmente útil para Dynamic Partitioning en S3
    Funciona con un JSON parsing engine como JQ-1.6.
    Los metadatos extraídos se usan como partition keys, headers o campos adicionales según la configuración del Firehose.

* **Lambda**: Permite invocar una función Lambda para transformar o filtrar registros. Muy flexible: puedes modificar el JSON, agregar campos, filtrar datos, etc.

* **AppendDelimiterToRecord**: Agrega un delimitador (por ejemplo \n) al final de cada registro. Útil si tus registros no terminan con un salto de línea y quieres que sean procesables como JSON en batch.


## 📁 Estructura del proyecto

El proyecto está estructurado para tener una carpeta con la IaC de los componentes en terraform y otra carpeta con 2 scripts de python para realizar pruebas enviando los eventos al bus. La estructura es:

```console
events_to_kinesis/
│
├── infra/
│ ├── data.tf           # Obtiene información de la cuenta de AWS
│ ├── eventbridge.tf    # Define bus, regla y targets de EventBridge
│ ├── firehose.tf       # Configuración del Firehose con Dynamic Partitioning y procesamiento
│ ├── iam.tf            # Roles y políticas necesarias
│ ├── locals.tf         # Variables locales (concatenación de bucket_name y account_id)
│ ├── main.tf           # Recurso principal
│ ├── outputs.tf        # Outputs del despliegue (ARNs, nombres)
│ ├── provider.tf       # Configuración del provider de AWS
│ ├── s3.tf             # Bucket S3 destino de Firehose
│ ├── variables.tf      # Declaración de variables que deben ser ingresados
│ └── terraform.tfvars  # Valores de las variables (deben ser ajustador por el usuario)
│
├── test/
│ ├── send_events_batch.py  # Script Python para enviar eventos en batch
│ └── send_events_one.py    # Script Python para enviar eventos uno por uno
│
└── .gitignore # Ignora estados de Terraform y archivos sensibles
```

---

## Despliegue de la infraestructura
Para desplegar los componentes es necesario seguir los siguientes pasos.

**Prerequisito**
Ingresar los valores de las variable en el archivo terraform.tfvars

1. Accede a la carpeta `infra/`:

```bash
cd infra
```

2. Inicializa Terraform:

```bash
terraform init
```

3 .Revisa el plan de ejecución:

```bash
terraform plan
```

4. Aplica los cambios:

```bash
terraform apply
```

5. Verifica los outputs para obtener los nombres/ARNs generados de los componentes desplegados(bus, Firehose, bucket, roles).


# Estructura del flujo de datos

1. EventBridge Custom Bus recibe eventos.
2. La regla de EventBridge filtra por source y detail-type.
3. La regla envía los eventos al Kinesis Data Firehose.
4. Firehose procesa los eventos con MetadataExtraction usando Dynamic Partitioning Keys (country, customerId) y los escribe en S3.
5. Los registros se almacenan en S3 en la ruta definida en prefix:

La estructura de almacenamiento en S3 quedará así:

![Estructura de almacenamiento](statics/estructura-almacenamiento.png)


```console
events/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/country=!{partitionKeyFromQuery:country}/customerId=!{partitionKeyFromQuery:customerId}/
```

# Prueba de envío de eventos

En la carpeta test/ se encuentran dos scripts Python para probar el flujo de eventos:

## Enviar eventos en batch

Archivo: send_events_batch.py
Envía varios eventos en un solo lote (batch):

```bash
cd test
python3 send_events_batch.py
```
Se enviarán 10 eventos por defecto.
Para cambiar la cantidad, modifica la variable total dentro del script.

## Enviar eventos uno por uno

Archivo: send_events_one.py
Envía los eventos uno a uno (útil para depuración o pruebas más controladas):

```bash
cd test
python3 send_events_one.py
```
Por defecto envía 10 eventos consecutivos.
Puedes modificar la cantidad cambiando la variable total dentro del script.


# Verificación de datos en S3

Accede al bucket configurado en firehose.tf.
Navega por las particiones creadas dinámicamente, por ejemplo:

```console
events/year=2025/month=10/day=02/country=co/customerId=5/
```

🔹 Recomendaciones

* Verificar que la regla de EventBridge esté Enabled para que los eventos lleguen a Firehose.
* Asegurarse que el rol de EventBridge tenga permisos para PutRecord/PutRecordBatch sobre el Firehose.
* En entornos de prueba, revisar que los eventos estén llegando al bucket correcto.

