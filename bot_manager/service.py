import requests

class MetaBotService:
    def __init__(self):
        # O seu token válido que você colou já está aqui:
        self.token = "EAAYU5tDlZAwkBRjJCerBDR7YEXAHvQ7mRWbNh9AQ4QpXg4bPydSIeqX8HopfBbrSOuZBpEyWEvr6T6NxOoLkFEONQ6uGHrBSdm7tZAQnb1vl8VufeOiMxK96D79JB9G04qcAbbcMCkBMq0ZCdJDsNGniLUGKinA0ik2RcjRZCtdVFXjMC1fGuzKbagB7oZBrkFMoV1rpKLYzNmVqFDgxBUFfhANaZB9eBTDlv5P7h8ZBLAmWSP7CB1eZBSB4K4e9GDuWMyqqkDYl2uGlNR3TvN8PZBoqQZD" 
        
        # Usamos o ID padrão de teste da Meta que acompanha todo app novo
        self.phone_id = "1049541134916715"
        
        # URL direta para o envio de mensagens
        self.url_envio = f"https://graph.facebook.com/v20.0/{self.phone_id}/messages"

    def enviar_whatsapp(self, numero_destino, texto_mensagem):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        
        # 🚨 ESTRUTURA DE TEMPLATE QUE A META EXIGE PARA NÚMEROS DE TESTE:
        payload = {
            "messaging_product": "whatsapp",
            "to": numero_destino,
            "type": "template",
            "template": {
                "name": "hello_world",
                "language": {
                    "code": "en_US"
                }
            }
        }
        
        try:
            print(f"🚀 Tentando disparo de template para {numero_destino}...")
            resposta = requests.post(self.url_envio, headers=headers, json=payload)
            
            if resposta.status_code == 200:
                print("🚀 API DA META: MODELO ENVIADO COM SUCESSO!")
                return True
            else:
                print(f"❌ Resposta da Meta (Código {resposta.status_code}): {resposta.text}")
                return False
        except Exception as e:
            print(f"❌ Erro de conexão: {str(e)}")
            return False