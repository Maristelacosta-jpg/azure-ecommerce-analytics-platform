# Azure Ecommerce Analytics Platform

Cloud Analytics Platform built with FastAPI, SQLite and Azure-ready architecture for Data Engineering, Business Intelligence and Data Analytics.

---

## Project Overview

This project simulates a corporate analytics environment for e-commerce, allowing data collection, storage, processing and visualization.

The architecture was designed to evolve from a local environment to a cloud-native Azure ecosystem.

---

## Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- Git
- GitHub

Future integrations:

- Azure SQL Database
- Azure Data Lake
- Azure Functions
- Azure Data Factory
- Azure Databricks
- Azure Synapse Analytics
- Power BI
- Docker
- Kubernetes

---

## Architecture

```text
FastAPI
    ↓
SQLite
    ↓
Azure SQL
    ↓
Azure Data Lake
    ↓
Azure Data Factory
    ↓
Azure Databricks
    ↓
Azure Synapse
    ↓
Power BI
```

## Current Features

### Clients

- List clients
- Create clients

### Products

- List products

### Sales

- List sales

---

## API Endpoints

### Home

```http
GET /
```

### Clients

```http
GET /clientes
POST /clientes
```

### Products

```http
GET /produtos
```

### Sales

```http
GET /vendas
```

---

## Project Structure

```text
api

├── app

│   ├── database
│   │   └── db.py

│   ├── models
│   │   └── cliente.py

│   ├── routes
│   │   ├── clientes.py
│   │   ├── produtos.py
│   │   ├── vendas.py
│   │   └── __init__.py

│   └── main.py

└── requirements.txt
```

---

## Running the Project

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

### Run application

```bash
python -m uvicorn api.app.main:app --reload
```

---

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

---

## Roadmap

### Backend

- [x] FastAPI
- [x] SQLite
- [x] Modular Routes
- [x] Swagger

### Cloud

- [ ] Azure SQL
- [ ] Azure Functions
- [ ] Azure Data Lake
- [ ] Azure Data Factory
- [ ] Azure Databricks
- [ ] Azure Synapse Analytics

### DevOps

- [ ] Docker
- [ ] GitHub Actions
- [ ] Kubernetes

### Analytics

- [ ] Power BI Dashboard
- [ ] KPI Layer
- [ ] Business Metrics
- [ ] Executive Reports

---

## Author

Maristela Costa

Business Intelligence | Data Analytics | Data Engineering | Cloud Computing
