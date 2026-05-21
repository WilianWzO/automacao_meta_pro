from django.contrib import admin
from .models import Lead, Mensagem

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('nome', 'telefone', 'plataforma_preferida', 'data_cadastro')
    search_fields = ('nome', 'telefone')

@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ('lead', 'data_programada', 'enviada', 'status_entrega')
    list_filter = ('enviada', 'data_programada')
