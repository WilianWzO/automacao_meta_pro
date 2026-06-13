from django.shortcuts import render
from .service import MetaBotService

def disparar_mensagem(request):
    if request.method == "POST":
        # Captura os dados vindos do formulário do HTML
        telefone = request.POST.get("telefone")
        mensagem = request.POST.get("mensagem")
        
        # Instancia e chama o serviço da API da Meta que ajustamos
        bot = MetaBotService()
        resultado_sucesso = bot.enviar_whatsapp(telefone, mensagem)
        
        # Correção definitiva do erro: tratamos o resultado como True ou False
        if resultado_sucesso:
            contexto = {
                "status": "sucesso",
                "mensagem_retorno": "🚀 Mensagem enviada com sucesso para a Meta!"
            }
            return render(request, "bot_manager/disparar.html", contexto)
        else:
            contexto = {
                "status": "erro",
                "mensagem_retorno": "❌ Falha no envio. Verifique o terminal do VS Code."
            }
            return render(request, "bot_manager/disparar.html", contexto)
            
    # Se for uma requisição GET, apenas carrega a página com o formulário limpo
    return render(request, "bot_manager/disparar.html")