# fornece os tipos de campos e recurso do ORM do Django
from django.db import models
from django.conf import settings
#fornece date e hora de acordo com as configurações do django
from django.utils import timezone

#Criação do model Cliente
class Cliente(models.Model):
    nome = models.CharField(max_length=150)
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

    def __str__(self):
        return self.nome


# Criação do model Equipamento
class Equipamento(models.Model):
    TIPO_CHOICES = (
        ("CELULAR", "Celular"),
        ("NOTEBOOK", "Notebook"),
        ("COMPUTADOR", "Computador"),
        ("TELEVISAO", "Televisão"),
        ("OUTRO", "Outro"),
    )

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name="equipamentos",
    )
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    numero_serie = models.CharField(max_length=100, blank=True)
    descricao = models.TextField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["marca", "modelo"]
        verbose_name = "Equipamento"
        verbose_name_plural = "Equipamentos"

    def __str__(self):
        return f"{self.marca} {self.modelo}"


#Criação do model Tecnico
class Tecnico(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20)
    especialidade = models.CharField(max_length=100)
    ativo = models.BooleanField(default=True)

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="tecnico",
        null=True,
        blank=True,
    )
    class Meta:
        ordering = ["nome"]
        verbose_name = "Técnico"
        verbose_name_plural = "Técnicos"

    def __str__(self):
        return self.nome


# Criação model OrdemServico
class OrdemServico(models.Model):
    STATUS_CHOICES = (
        ("RECEBIDA", "Recebida"),
        ("EM_ANALISE", "Em análise"),
        ("AGUARDANDO_APROVACAO", "Aguardando aprovação"),
        ("AGUARDANDO_PECAS", "Aguardando peças"),
        ("EM_REPARO", "Em reparo"),
        ("CONCLUIDA", "Concluída"),
        ("ENTREGUE", "Entregue"),
        ("CANCELADA", "Cancelada"),
    )

    PRIORIDADE_CHOICES = (
        ("BAIXA", "Baixa"),
        ("NORMAL", "Normal"),
        ("ALTA", "Alta"),
        ("URGENTE", "Urgente"),
    )

    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.PROTECT,
        related_name="ordens_servico",
    )
    tecnico = models.ForeignKey(
        Tecnico,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ordens_servico",
    )
    descricao_problema = models.TextField()
    diagnostico = models.TextField(blank=True)
    status = models.CharField(
        max_length=25,
        choices=STATUS_CHOICES,
        default="RECEBIDA",
    )
    prioridade = models.CharField(
        max_length=10,
        choices=PRIORIDADE_CHOICES,
        default="NORMAL",
    )
    orcamento = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    orcamento_aprovado = models.BooleanField(default=False)
    data_entrada = models.DateTimeField(default=timezone.now)
    data_previsao = models.DateTimeField(null=True, blank=True)
    data_saida = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-data_entrada"]
        verbose_name = "Ordem de serviço"
        verbose_name_plural = "Ordens de serviço"

    def __str__(self):
        return f"OS #{self.pk} - {self.equipamento}"


# Criação model Pagamento
class Pagamento(models.Model):
    FORMA_PAGAMENTO_CHOICES = (
        ("DINHEIRO", "Dinheiro"),
        ("PIX", "Pix"),
        ("CREDITO", "Cartão de crédito"),
        ("DEBITO", "Cartão de débito"),
        ("OUTRO", "Outro"),
    )

    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.PROTECT,
        related_name="pagamentos",
    )
    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    data_pagamento = models.DateTimeField(default=timezone.now)
    forma_pagamento = models.CharField(
        max_length=20,
        choices=FORMA_PAGAMENTO_CHOICES,
    )
    observacao = models.TextField(blank=True)

    class Meta:
        ordering = ["-data_pagamento"]
        verbose_name = "Pagamento"
        verbose_name_plural = "Pagamentos"

    def __str__(self):
        return f"Pagamento de R$ {self.valor} - OS #{self.ordem_servico_id}"