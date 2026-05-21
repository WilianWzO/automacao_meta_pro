from django.db import models

class Lead(models.Model):
    PLATAFORMA_CHOICES = [
        ('whatsapp', 'WhatsApp'),
        ('instagram', 'Instagram'),
    ]
    
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, unique=True, help_text="Ex: 5527999999999")
    instagram_user = models.CharField(max_length=100, blank=True, null=True)
    plataforma_preferida = models.CharField(max_length=20, choices=PLATAFORMA_CHOICES, default='whatsapp')
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} - {self.plataforma_preferida}"

class Mensagem(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='mensagens')
    texto = models.TextField()
    data_programada = models.DateTimeField()
    enviada = models.BooleanField(default=False)
    status_entrega = models.CharField(max_length=50, blank=True, null=True) # Ex: Entregue, Lido, Falhou

    def __str__(self):
        return f"Mensagem para {self.lead.nome} em {self.data_programada}"
