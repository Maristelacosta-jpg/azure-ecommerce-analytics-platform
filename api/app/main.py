from fastapi import FastAPI

from api.app.routes.clientes import router as clientes_router
from api.app.routes.produtos import router as produtos_router
from api.app.routes.vendas import router as vendas_router

app = FastAPI(
    title="Azure Ecommerce Analytics Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Plataforma de Análise na Nuvem"
    }

app.include_router(clientes_router)
app.include_router(produtos_router)
app.include_router(vendas_router)
