import os
import hmac
import hashlib
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "mi_token_secreto")
ACCESS_TOKEN = os.environ.get("ACCESS_TOKEN", "")
APP_SECRET   = os.environ.get("APP_SECRET", "")
KEYWORD      = "GUIA"

DM_MESSAGE = """Oye, mil gracias por comentar mi ultimo Reel.

Tal como prometi, aqui tienes los 3 indicadores clave para saber si tu serie ha sido efectiva o si te has quedado a medio gas:

Perdida de velocidad involuntaria: Si la ultima repeticion sale a la misma velocidad que la primera, no ha habido intensidad. En las series efectivas, la velocidad baja aunque tu intentes subir la barra rapido.

El RPE (Esfuerzo Percibido): Para ganar masa muscular, tienes que terminar sintiendo que, como mucho, podrias haber hecho 1 o 2 repeticiones mas (RPE 8-9). Si podias hacer 5 mas, era una serie de calentamiento.

Fallo tecnico vs. Fallo muscular: Si dejas de hacer el ejercicio porque te duele la articulacion o pierdes la postura, no estas llegando al limite del musculo. El limite real es cuando la tecnica es perfecta pero el musculo ya no puede desplazar el peso.

De estos tres puntos... En cual crees que fallas mas a dia de hoy? Cuentame y vemos si te puedo echar un cable con eso."""


@app.route("/webhook", methods=["GET"])
def verify_webhook():
    mode      = request.args.get("hub.mode")
    token     = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Token invalido", 403


@app.route("/webhook", methods=["POST"])
def receive_webhook():
    if APP_SECRET:
        sig = request.headers.get("X-Hub-Signature-256", "")
        expected = "sha256=" + hmac.new(
            APP_SECRET.encode(), request.data, hashlib.sha256
        ).hexdigest()
        if not hmac.compare_digest(sig, expected):
            return "Firma invalida", 403

    data = request.get_json(silent=True) or {}
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            if change.get("field") != "comments":
                continue
            value   = change.get("value", {})
            text    = value.get("text", "").upper()
            user_id = value.get("from", {}).get("id")
            if KEYWORD in text and user_id:
                print(f"Palabra clave detectada de usuario {user_id}")
                send_dm(user_id, DM_MESSAGE)

    return jsonify({"status": "ok"}), 200


def send_dm(recipient_id, message):
    url = "https://graph.facebook.com/v19.0/me/messages"
    response = requests.post(
        url,
        json={"recipient": {"id": recipient_id}, "message": {"text": message}, "messaging_type": "RESPONSE"},
        params={"access_token": ACCESS_TOKEN},
        timeout=10,
    )
    if response.ok:
        print(f"DM enviado a {recipient_id}")
    else:
        print(f"Error: {response.status_code} - {response.text}")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
