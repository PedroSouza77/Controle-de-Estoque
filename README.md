# StockControl 📦

Sistema de controle de estoque desenvolvido como projeto acadêmico, utilizando Python, Flask, PostgreSQL e Docker Compose.

## Tecnologias utilizadas

- Python
- Flask
- PostgreSQL 16
- Docker e Docker Compose
- SQLAlchemy
- HTML, CSS e JavaScript

## Funcionalidades

- Cadastro de produtos.
- Listagem e consulta de produtos.
- Edição e exclusão.
- Pesquisa por nome.
- Validação dos dados.
- Prevenção de produtos duplicados, desconsiderando letras maiúsculas e minúsculas.

## Como executar o projeto

### Pré-requisitos

- Python instalado.
- Docker Desktop instalado e em execução.
- Git instalado.

### Passo 1 — Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Acesse a pasta:

```bash
cd Controle_Estoque
```

### Passo 2 — Configurar o ambiente

Crie o arquivo `.env` a partir do modelo:

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Windows CMD:**

```cmd
copy .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```
Configure as credenciais necessárias no arquivo `.env`.

### Passo 3 — Baixar e iniciar o PostgreSQL

Para baixar a imagem:

```bash
docker compose pull
```

Para iniciar o container:

```bash
docker compose up -d
```

O parâmetro `-d` executa o container em segundo plano, permitindo continuar utilizando o terminal.

### Passo 4 — Verificar o container

```bash
docker compose ps
```

Para acompanhar os logs:

```bash
docker compose logs -f postgres
```

### Passo 5 — Criar o ambiente virtual Python

O projeto utiliza um ambiente virtual (`venv`) para isolar as dependências do Python, evitando conflitos com outros projetos instalados na máquina.

Entre na pasta do backend:

```bash
cd backend
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

### Passo 6 — Ativar o ambiente virtual

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**Linux:**

```bash
source venv/bin/activate
```

Após a ativação, o terminal deverá apresentar `(venv)` antes do caminho atual.

Sempre que abrir um novo terminal para trabalhar no projeto, será necessário ativar novamente o ambiente virtual.

### Passo 7 — Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

Isso instalará as bibliotecas necessárias para executar o Flask e conectar ao PostgreSQL.

### Passo 8 — Executar a aplicação

Ainda dentro da pasta `backend`, com o ambiente virtual ativado, execute:

```bash
python app.py
```

Acesse pelo navegador:

http://127.0.0.1:5000

## 8. Comandos Docker utilizados

| Comando | Descrição |
|---|---|
| `docker compose pull` | Baixa as imagens configuradas |
| `docker compose up -d` | Cria e inicia os containers |
| `docker compose ps` | Exibe o estado dos serviços |
| `docker compose logs -f postgres` | Exibe os logs do PostgreSQL |
| `docker compose stop` | Para os containers |
| `docker compose start` | Inicia containers existentes |
| `docker compose down` | Para e remove containers e rede do projeto |
| `docker compose down -v` | Remove também os volumes associados |

## 9. API REST

| Método | Rota | Funcionalidade |
|---|---|---|
| GET | `/api/produtos` | Listar produtos |
| GET | `/api/produtos/{id}` | Buscar produto |
| POST | `/api/produtos` | Cadastrar produto |
| PUT | `/api/produtos/{id}` | Atualizar produto |
| DELETE | `/api/produtos/{id}` | Excluir produto |

As rotas podem ser testadas utilizando o Insomnia , Postman ou ThunderClient (Extensão VScode).

## Considerações finais

Este projeto foi desenvolvido com o objetivo de colocar em prática e aprimorar os conhecimentos em desenvolvimento de aplicações, Python com Flask, banco de dados PostgreSQL, Docker e Docker Compose, utilizando arquivos YAML para configurar e gerenciar os serviços. Além de desenvolver um sistema de controle de estoque funcional, a proposta foi compreender melhor como essas tecnologias podem trabalhar juntas em um projeto real.
