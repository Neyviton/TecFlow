# TecFlow 🔧

**TecFlow** é um sistema web de gerenciamento de assistência técnica desenvolvido com Django, projetado para facilitar o controle de clientes, equipamentos, ordens de serviço, técnicos e pagamentos, centralizando as operações de uma assistência técnica em uma única plataforma.

## 📌 Sobre o projeto

O TecFlow busca simplificar a rotina de uma assistência técnica, permitindo o gerenciamento organizado de informações, acompanhamento de serviços e controle de pagamentos, com uma interface intuitiva e funcionalidades integradas.

O projeto foi desenvolvido como parte de um trabalho colaborativo, utilizando Python, Django e boas práticas de desenvolvimento web.

## 🚀 Funcionalidades

- **Dashboard:** painel inicial com acesso aos módulos do sistema.
- **Clientes:** cadastro, consulta, edição e exclusão de clientes.
- **Equipamentos:** gerenciamento dos equipamentos registrados.
- **Ordens de Serviço:** criação, consulta, atualização e acompanhamento de ordens de serviço.
- **Técnicos:** gerenciamento dos técnicos responsáveis pelos serviços.
- **Pagamentos:** registro, consulta, edição e controle de pagamentos.
- **Autenticação:** login, logout e controle de acesso.
- **Sessões:** gerenciamento de sessões de usuários autenticados.
- **Mensagens:** feedback para operações realizadas no sistema.
- **Validações:** regras para garantir a consistência dos dados cadastrados.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem principal.
- **Django:** framework web.
- **SQLite:** banco de dados.
- **HTML5:** estrutura das páginas.
- **CSS3:** estilização.
- **Git:** controle de versão.
- **GitHub:** repositório e colaboração.

## 📂 Estrutura do projeto

```text
TecFlow/
├── tecflow-django/
│   ├── assistencia/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── core/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── ...
│   ├── templates/
│   │   ├── assistencia/
│   │   ├── registration/
│   │   └── base.html
│   ├── manage.py
│   └── ...
└── README.md
```

## ⚙️ Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git instalado.
- Terminal ou PowerShell.

### 1. Clone o repositório

```bash
git clone https://github.com/Neyviton/TecFlow.git
```

### 2. Entre na pasta do projeto

```bash
cd TecFlow/tecflow-django
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

**Windows:**

```powershell
venv\Scripts\Activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 5. Instale o Django

```bash
pip install django
```

### 6. Execute as migrações

```bash
python manage.py migrate
```

### 7. Crie um superusuário (opcional)

```bash
python manage.py createsuperuser
```

### 8. Inicie o servidor

```bash
python manage.py runserver
```

### 9. Acesse o sistema

Abra seu navegador e acesse:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 🔐 Administração

O Django disponibiliza uma interface administrativa para gerenciamento dos dados.

Após criar um superusuário, acesse:

[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## 📋 Regras e validações

O sistema possui validações para auxiliar na integridade das operações, incluindo:

- Validação de dados nos formulários.
- Controle de acesso às funcionalidades protegidas.
- Regras relacionadas às ordens de serviço.
- Validação de valores de orçamento e pagamentos.
- Proteção de operações que possam comprometer a integridade dos dados.

## 👥 Equipe de desenvolvimento

Projeto desenvolvido colaborativamente por:

- Iran
- Dyelson
- Franklin
- Rian
- Roberto

## 📚 Objetivo acadêmico

O TecFlow foi desenvolvido com o propósito de aplicar conhecimentos de desenvolvimento web, banco de dados, arquitetura MVC/MVT, autenticação, CRUD, integração de funcionalidades, controle de versão e trabalho colaborativo.
