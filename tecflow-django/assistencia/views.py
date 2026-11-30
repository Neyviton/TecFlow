# ImportaÃ§Ãµes
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import (
    AndamentoOrdemForm,
    ClienteForm,
    EquipamentoForm,
    OrdemServicoForm,
    PagamentoForm,
    TecnicoForm,
)
from .models import Cliente, Equipamento, Tecnico, OrdemServico, Pagamento


# =========================
# DASHBOARD
# =========================

def dashboard(request):
    return render(request, 'assistencia/dashboard.html')


# =========================
# CLIENTES
# =========================

def clientes_lista(request):
    termo = request.GET.get('q', '').strip()
    clientes = Cliente.objects.all().order_by('nome')

    if termo:
        clientes = clientes.filter(
            Q(nome__icontains=termo)
            | Q(telefone__icontains=termo)
            | Q(email__icontains=termo)
        )

    return render(
        request,
        'assistencia/clientes/lista.html',
        {'clientes': clientes},
    )


def cliente_criar(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente cadastrado com sucesso!')
            return redirect('assistencia:clientes_lista')
    else:
        form = ClienteForm()

    return render(
        request,
        'assistencia/clientes/formulario.html',
        {'titulo': 'Cadastrar cliente', 'form': form},
    )


def cliente_detalhes(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)

    return render(
        request,
        'assistencia/clientes/detalhes.html',
        {'cliente': cliente},
    )


def cliente_editar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso!')
            return redirect(
                'assistencia:cliente_detalhes',
                pk=cliente.pk,
            )
    else:
        form = ClienteForm(instance=cliente)

    return render(
        request,
        'assistencia/clientes/formulario.html',
        {
            'titulo': 'Editar cliente',
            'cliente': cliente,
            'form': form,
        },
    )


@require_POST
def cliente_excluir(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)

    try:
        cliente.delete()
        messages.success(request, 'Cliente excluÃ­do com sucesso!')
    except ProtectedError:
        messages.error(
            request,
            'NÃ£o Ã© possÃ­vel excluir este cliente porque existem '
            'equipamentos vinculados a ele.',
        )

    return redirect('assistencia:clientes_lista')


# =========================
# EQUIPAMENTOS
# =========================

def equipamentos_lista(request):
    termo = request.GET.get('q', '').strip()

    equipamentos = Equipamento.objects.select_related(
        'cliente'
    ).all().order_by('-pk')

    if termo:
        equipamentos = equipamentos.filter(
            Q(cliente__nome__icontains=termo)
            | Q(tipo__icontains=termo)
            | Q(marca__icontains=termo)
            | Q(modelo__icontains=termo)
            | Q(numero_serie__icontains=termo)
        )

    return render(
        request,
        'assistencia/equipamentos/lista.html',
        {'equipamentos': equipamentos},
    )


def equipamento_criar(request):
    if request.method == 'POST':
        form = EquipamentoForm(request.POST)

        if form.is_valid():
            equipamento = form.save()
            messages.success(
                request,
                'Equipamento cadastrado com sucesso!',
            )
            return redirect(
                'assistencia:equipamento_detalhes',
                pk=equipamento.pk,
            )
    else:
        form = EquipamentoForm()

    return render(
        request,
        'assistencia/equipamentos/formulario.html',
        {
            'titulo': 'Cadastrar equipamento',
            'modo': 'criar',
            'form': form,
        },
    )


def equipamento_detalhes(request, pk):
    equipamento = get_object_or_404(
        Equipamento.objects.select_related('cliente'),
        pk=pk,
    )

    return render(
        request,
        'assistencia/equipamentos/detalhes.html',
        {'equipamento': equipamento},
    )


def equipamento_editar(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)

    if request.method == 'POST':
        form = EquipamentoForm(
            request.POST,
            instance=equipamento,
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Equipamento atualizado com sucesso!',
            )
            return redirect(
                'assistencia:equipamento_detalhes',
                pk=equipamento.pk,
            )
    else:
        form = EquipamentoForm(instance=equipamento)

    return render(
        request,
        'assistencia/equipamentos/formulario.html',
        {
            'titulo': 'Editar equipamento',
            'modo': 'editar',
            'equipamento': equipamento,
            'form': form,
        },
    )


@require_POST
def equipamento_excluir(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)

    try:
        equipamento.delete()
        messages.success(
            request,
            'Equipamento excluÃ­do com sucesso!',
        )
        return redirect('assistencia:equipamentos_lista')

    except ProtectedError:
        messages.error(
            request,
            'NÃ£o Ã© possÃ­vel excluir este equipamento porque ele '
            'estÃ¡ vinculado a uma ordem de serviÃ§o.',
        )
        return redirect(
            'assistencia:equipamento_detalhes',
            pk=equipamento.pk,
        )


# =========================
# ORDENS DE SERVIÃ‡O
# =========================

def ordens_servico_lista(request):
    termo = request.GET.get('q', '').strip()

    ordens = OrdemServico.objects.select_related(
        'equipamento',
        'equipamento__cliente',
        'tecnico',
    ).all().order_by('-pk')

    if termo:
        ordens = ordens.filter(
            Q(equipamento__cliente__nome__icontains=termo)
            | Q(equipamento__marca__icontains=termo)
            | Q(equipamento__modelo__icontains=termo)
            | Q(descricao_problema__icontains=termo)
            | Q(status__icontains=termo)
        )

    return render(
        request,
        'assistencia/ordens/lista.html',
        {'ordens': ordens},
    )


def ordem_servico_criar(request):
    if request.method == 'POST':
        form = OrdemServicoForm(request.POST)

        if form.is_valid():
            ordem = form.save()
            messages.success(
                request,
                'Ordem de serviÃ§o cadastrada com sucesso!',
            )
            return redirect(
                'assistencia:ordem_servico_detalhes',
                pk=ordem.pk,
            )
    else:
        form = OrdemServicoForm()

    return render(
        request,
        'assistencia/ordens/formulario.html',
        {
            'titulo': 'Cadastrar ordem de serviÃ§o',
            'modo': 'criar',
            'form': form,
        },
    )


def ordem_servico_detalhes(request, pk):
    ordem = get_object_or_404(
        OrdemServico.objects.select_related(
            'equipamento',
            'equipamento__cliente',
            'tecnico',
        ),
        pk=pk,
    )

    return render(
        request,
        'assistencia/ordens/detalhes.html',
        {'ordem': ordem},
    )


def ordem_servico_editar(request, pk):
    ordem = get_object_or_404(OrdemServico, pk=pk)

    if request.method == 'POST':
        form = OrdemServicoForm(
            request.POST,
            instance=ordem,
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Ordem de serviÃ§o atualizada com sucesso!',
            )
            return redirect(
                'assistencia:ordem_servico_detalhes',
                pk=ordem.pk,
            )
    else:
        form = OrdemServicoForm(instance=ordem)

    return render(
        request,
        'assistencia/ordens/formulario.html',
        {
            'titulo': 'Editar ordem de serviÃ§o',
            'modo': 'editar',
            'ordem': ordem,
            'form': form,
        },
    )


# =========================
# PAGAMENTOS
# =========================

def pagamentos_lista(request):
    pagamentos = Pagamento.objects.select_related(
        'ordem_servico',
    ).all().order_by('-pk')

    return render(
        request,
        'assistencia/pagamentos/lista.html',
        {'pagamentos': pagamentos},
    )


def pagamento_criar(request):
    if request.method == 'POST':
        form = PagamentoForm(request.POST)

        if form.is_valid():
            pagamento = form.save()
            messages.success(
                request,
                'Pagamento cadastrado com sucesso!',
            )
            return redirect(
                'assistencia:pagamento_detalhes',
                pk=pagamento.pk,
            )
    else:
        form = PagamentoForm()

    return render(
        request,
        'assistencia/pagamentos/formulario.html',
        {
            'titulo': 'Cadastrar pagamento',
            'modo': 'criar',
            'form': form,
        },
    )


def pagamento_detalhes(request, pk):
    pagamento = get_object_or_404(
        Pagamento.objects.select_related('ordem_servico'),
        pk=pk,
    )

    return render(
        request,
        'assistencia/pagamentos/detalhes.html',
        {'pagamento': pagamento},
    )


def pagamento_editar(request, pk):
    pagamento = get_object_or_404(Pagamento, pk=pk)

    if request.method == 'POST':
        form = PagamentoForm(
            request.POST,
            instance=pagamento,
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Pagamento atualizado com sucesso!',
            )
            return redirect(
                'assistencia:pagamento_detalhes',
                pk=pagamento.pk,
            )
    else:
        form = PagamentoForm(instance=pagamento)

    return render(
        request,
        'assistencia/pagamentos/formulario.html',
        {
            'titulo': 'Editar pagamento',
            'modo': 'editar',
            'pagamento': pagamento,
            'form': form,
        },
    )

# =========================
# TECNICOS
# =========================

def tecnicos_lista(request):
    termo = request.GET.get('q', '').strip()
    tecnicos = Tecnico.objects.all().order_by('nome')

    if termo:
        tecnicos = tecnicos.filter(
            Q(nome__icontains=termo)
            | Q(email__icontains=termo)
            | Q(telefone__icontains=termo)
            | Q(especialidade__icontains=termo)
        )

    return render(
        request,
        'assistencia/tecnicos/lista.html',
        {'tecnicos': tecnicos},
    )


def tecnico_criar(request):
    if request.method == 'POST':
        form = TecnicoForm(request.POST)

        if form.is_valid():
            tecnico = form.save()
            messages.success(request, 'Tecnico cadastrado com sucesso!')
            return redirect('assistencia:tecnico_detalhes', pk=tecnico.pk)
    else:
        form = TecnicoForm()

    return render(
        request,
        'assistencia/tecnicos/formulario.html',
        {'titulo': 'Cadastrar tecnico', 'form': form},
    )


def tecnico_detalhes(request, pk):
    tecnico = get_object_or_404(Tecnico, pk=pk)

    return render(
        request,
        'assistencia/tecnicos/detalhes.html',
        {'tecnico': tecnico},
    )


def tecnico_editar(request, pk):
    tecnico = get_object_or_404(Tecnico, pk=pk)

    if request.method == 'POST':
        form = TecnicoForm(request.POST, instance=tecnico)

        if form.is_valid():
            form.save()
            messages.success(request, 'Tecnico atualizado com sucesso!')
            return redirect('assistencia:tecnico_detalhes', pk=tecnico.pk)
    else:
        form = TecnicoForm(instance=tecnico)

    return render(
        request,
        'assistencia/tecnicos/formulario.html',
        {'titulo': 'Editar tecnico', 'tecnico': tecnico, 'form': form},
    )


@require_POST
def tecnico_excluir(request, pk):
    tecnico = get_object_or_404(Tecnico, pk=pk)

    try:
        tecnico.delete()
        messages.success(request, 'Tecnico excluido com sucesso!')
        return redirect('assistencia:tecnicos_lista')
    except ProtectedError:
        messages.error(
            request,
            'Nao foi possivel excluir este tecnico porque ele possui '
            'um usuario vinculado que protege sua exclusao.',
        )
        return redirect('assistencia:tecnico_detalhes', pk=tecnico.pk)


# =========================
# AREA DO TECNICO
# =========================

# Mensagem mostrada quando o usuário não é um técnico ativo
MSG_SEM_TECNICO = 'Acesso negado: sua conta não está ligada a um técnico ativo.'


# Procura o técnico ativo ligado ao usuário que fez login.
# Retorna None se o usuário não for um técnico.
def obter_tecnico(request):
    return Tecnico.objects.filter(usuario=request.user, ativo=True).first()


# Mensagem de acesso negado e volta para o início
def acesso_negado(request, texto):
    messages.error(request, texto)
    return redirect('assistencia:dashboard')


# Painel: dados do técnico, total de ordens e resumo por status
# Template: assistencia/tecnico/painel.html
@login_required
def painel_tecnico(request):
    tecnico = obter_tecnico(request)

    if tecnico is None:
        return acesso_negado(request, MSG_SEM_TECNICO)

    # Somente as ordens deste técnico
    ordens = OrdemServico.objects.filter(tecnico=tecnico)

    # Quantas ordens existem em cada status
    # (uma contagem por status: é simples de ler e a lista é pequena)
    resumo = []
    for codigo, nome in OrdemServico.STATUS_CHOICES:
        resumo.append({
            'status': nome,
            'total': ordens.filter(status=codigo).count(),
        })

    # Ordens que ainda precisam de trabalho do técnico
    em_aberto = ordens.exclude(
        status__in=['CONCLUIDA', 'ENTREGUE', 'CANCELADA']
    ).count()

    # As 5 ordens mais recentes
    recentes = ordens.select_related(
        'equipamento',
        'equipamento__cliente',
    )[:5]

    return render(
        request,
        'assistencia/tecnico/painel.html',
        {
            'tecnico': tecnico,
            'total_ordens': ordens.count(),
            'em_aberto': em_aberto,
            'resumo': resumo,
            'ordens_recentes': recentes,
        },
    )


# Lista só as ordens do técnico logado
# Template: assistencia/tecnico/minhas_ordens.html
@login_required
def minhas_ordens(request):
    tecnico = obter_tecnico(request)

    if tecnico is None:
        return acesso_negado(request, MSG_SEM_TECNICO)

    ordens = OrdemServico.objects.filter(tecnico=tecnico).select_related(
        'equipamento',
        'equipamento__cliente',
    )

    return render(
        request,
        'assistencia/tecnico/minhas_ordens.html',
        {
            'tecnico': tecnico,
            'ordens': ordens,
        },
    )


# Mostra os detalhes de uma ordem e permite atualizar o andamento
# Template: assistencia/tecnico/detalhes_ordem.html
@login_required
def detalhes_ordem(request, pk):
    tecnico = obter_tecnico(request)

    if tecnico is None:
        return acesso_negado(request, MSG_SEM_TECNICO)

    ordem = get_object_or_404(
        OrdemServico.objects.select_related(
            'equipamento',
            'equipamento__cliente',
        ),
        pk=pk,
    )

    # Segurança: o técnico só vê e altera as próprias ordens
    if ordem.tecnico_id != tecnico.pk:
        messages.error(
            request,
            'Acesso negado: esta ordem não está atribuída a você.',
        )
        return redirect('assistencia:minhas_ordens')

    # Ordem já entregue ou cancelada não pode mais ser alterada
    ordem_fechada = ordem.status in ['ENTREGUE', 'CANCELADA']

    if request.method == 'POST':
        if ordem_fechada:
            messages.warning(
                request,
                'Esta ordem está encerrada e não pode ser alterada.',
            )
            return redirect('assistencia:detalhes_ordem', pk=ordem.pk)

        form = AndamentoOrdemForm(request.POST, instance=ordem)

        if form.is_valid():
            form.save()
            messages.success(request, 'Ordem de serviço atualizada!')
            return redirect('assistencia:detalhes_ordem', pk=ordem.pk)

        messages.error(request, 'Erro ao atualizar a ordem. Verifique os campos.')
    else:
        form = AndamentoOrdemForm(instance=ordem)

    return render(
        request,
        'assistencia/tecnico/detalhes_ordem.html',
        {
            'tecnico': tecnico,
            'ordem': ordem,
            'form': form,
            'ordem_fechada': ordem_fechada,
        },
    )
