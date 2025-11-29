from flask import Flask, request, jsonify
import os
from uuid import uuid4

app = Flask(__name__)

# Almacenamiento en memoria
tickets = {}

# ID de la instancia detras del balanceador (se pasa por variable de entorno)
INSTANCE_ID = os.getenv("INSTANCE_ID", "local-instance")


@app.route("/tickets", methods=["POST"])
def crear_ticket():
    """
    Crea un nuevo ticket.
    JSON de entrada:
    {
      "cliente_id": "...",
      "asunto": "...",
      "descripcion": "...",
      "prioridad": "..."
    }
    """
    data = request.get_json(force=True)

    # Validacion basica
    required_fields = ["cliente_id", "asunto", "descripcion", "prioridad"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Falta el campo: {field}"}), 400

    ticket_id = str(uuid4())

    ticket = {
        "id": ticket_id,
        "cliente_id": data["cliente_id"],
        "asunto": data["asunto"],
        "descripcion": data["descripcion"],
        "prioridad": data["prioridad"],
        "id_balanceador": INSTANCE_ID   # quien atendio la peticion
    }

    tickets[ticket_id] = ticket

    return jsonify(ticket), 201


@app.route("/tickets", methods=["GET"])
def obtener_todos():
    """
    Devuelve todos los tickets almacenados.
    """
    return jsonify(list(tickets.values())), 200


@app.route("/tickets/<ticket_id>", methods=["GET"])
def obtener_uno(ticket_id):
    """
    Devuelve un ticket por ID.
    """
    ticket = tickets.get(ticket_id)
    if not ticket:
        return jsonify({"error": "Ticket no encontrado"}), 404

    return jsonify(ticket), 200


@app.route("/health", methods=["GET"])
def health():
    """
    Endpoint simple de salud de la instancia.
    Útil para probar el balanceador.
    """
    return jsonify({"status": "ok", "instance": INSTANCE_ID}), 200


if __name__ == "__main__":
    # Para correr localmente sin Docker
    app.run(host="0.0.0.0", port=5000, debug=True)