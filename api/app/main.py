from fastapi import FastAPI

app = FastAPI(
    title="Azure Ecommerce Analytics Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Cloud Analytics Platform"}

@app.get("/products")
def products():
    return [
        {
            "id": 1,
            "name": "Notebook",
            "price": 4500
        }
    ]

@app.get("/customers")
def customers():
    return [
        {
            "id": 1,
            "name": "Maria Silva"
        }
    ]

@app.get("/orders")
def orders():
    return [
        {
            "id": 1,
            "customer": "Maria Silva",
            "product": "Notebook",
            "value": 4500
        }
    ]
