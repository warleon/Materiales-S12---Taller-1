import boto3
import uuid
import os
import json


def log_info(data: dict):
    print(json.dumps({"tipo": "INFO", "log_datos": data}))


def log_error(data: dict):
    print(json.dumps({"tipo": "ERROR", "log_datos": data}))


def lambda_handler(event, context):
    try:
        # Log entrada
        log_info({"event": event})

        tenant_id = event["body"]["tenant_id"]
        pelicula_datos = event["body"]["pelicula_datos"]
        nombre_tabla = os.environ["TABLE_NAME"]

        # Crear objeto de película
        uuidv4 = str(uuid.uuid4())
        pelicula = {
            "tenant_id": tenant_id,
            "uuid": uuidv4,
            "pelicula_datos": pelicula_datos,
        }

        # Guardar en DynamoDB
        dynamodb = boto3.resource("dynamodb")
        table = dynamodb.Table(nombre_tabla)
        response = table.put_item(Item=pelicula)

        # Log salida
        log_info({"pelicula_creada": pelicula, "dynamodb_response": response})

        return {"statusCode": 200, "pelicula": pelicula, "response": response}

    except Exception as e:
        # Log de error en formato estándar
        log_error(
            {
                "mensaje": "Error procesando CrearPelicula",
                "error": str(e),
                "event": event,
            }
        )

        return {"statusCode": 500, "error": "Error interno al crear película"}
