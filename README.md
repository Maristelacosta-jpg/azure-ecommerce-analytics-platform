# Azure Ecommerce Analytics Platform

Plataforma de Analytics para E-commerce desenvolvida com FastAPI, SQLite e arquitetura preparada para integração com serviços Azure.

## Objetivo

Este projeto simula um ambiente corporativo de análise de dados para e-commerce, permitindo coleta, armazenamento, processamento e visualização de informações comerciais.

## Tecnologias

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- GitHub

## Estrutura do Projeto

```text
api/

├── app/
│   ├── database/
│   │   └── db.py
│   │
│   ├── models/
│   │   └── cliente.py
│   │
│   ├── routes/
│   │   ├── clientes.py
│   │   ├── produtos.py
│   │   └── vendas.py
│   │
│   └── main.py
│
└── requirements.txt
```

## Funcionalidades

### Clientes

- Listar clientes
- Cadastrar clientes

### Produtos

- Listar produtos

### Vendas

- Listar vendas

## Endpoints

### Home

```http
GET /
```

### Clientes

```http
GET /clientes
POST /clientes
```

### Produtos

```http
GET /produtos
```

### Vendas

```http
GET /vendas
```

## Executando o Projeto

### Clonar

```bash
git clone <repositorio>
```

### Criar ambiente virtual

```bash
python -m venv venv
```

### Ativar ambiente

Windows

```bash
venv\Scripts\activate
```

### Instalar dependências

```bash
pip install fastapi uvicorn pydantic
```

### Executar API

```bash
python -m uvicorn api.app.main:app --reload
```

## Swagger

Após iniciar o servidor:

```text
http://127.0.0.1:8000/docs
```

## Roadmap

- [x] FastAPI
- [x] SQLite
- [x] CRUD de Clientes
- [x] Rotas Modulares
- [ ] Docker
- [ ] GitHub Actions
- [ ] Azure SQL Database
- [ ] Azure Data Lake
- [ ] Azure Functions
- [ ] Azure Data Factory
- [ ] Azure Databricks
- [ ] Azure Synapse Analytics
- [ ] Power BI Dashboard

## Autor

Maristela Costa

Projeto desenvolvido para estudos de Backend, Data Analytics, Cloud Computing e Engenharia de Dados.
