from fastapi import FastAPI

app = FastAPI(
    title="Azure Ecommerce Analytics Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Plataforma de Análise na Nuvem"}

@app.get("/clientes")
def clientes():
    return [
        {
            "id": 1,
            "nome": "Maria Silva",
            "cidade": "Curitiba"
        },
        {
            "id": 2,
            "nome": "João Santos",
            "cidade": "São Paulo"
        }
    ]

@app.get("/produtos")
def produtos():
    return [
        {
            "id": 1,
            "produto": "Notebook",
            "preco": 4500
        },
        {
            "id": 2,
            "produto": "Mouse",
            "preco": 120
        }
    ]

@app.get("/vendas")
def vendas():
    return [
        {
            "id": 1,
            "cliente": "Maria Silva",
            "produto": "Notebook",
            "valor": 4500
        }
    ]
