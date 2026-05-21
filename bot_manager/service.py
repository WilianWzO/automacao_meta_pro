import requests
import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

class MetaBotService:
    def __init__(self):
        self.token = os.getenv("WHATSAPP_TOKEN")
        self.phone_id = os.getenv("PHONE_NUMBER_ID")
        self.url = f"https://graph.facebook.com/v20.0/{self.phone_id}/messages"

    def enviar_whatsapp(self, telefone_destino, texto):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }
        
        data = {
            "messaging_product": "whatsapp",
            "to": telefone_destino,
            "type": "template",
            "template": {
                "name": "hello_world",
                "language": {"code": "en_US"}
            }
        }

        response = requests.post(self.url, headers=headers, json=data)
        return response.json()