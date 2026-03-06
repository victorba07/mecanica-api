from fastapi import FastAPI
from routers.cliente_router import router as cliente_router
from routers.servicios_router import router as servicios_router

app = FastAPI(title="Mecanica API", version="1.0.0")

app.include_router(cliente_router, prefix="/api", tags=["Mecanica"])
app.include_router(servicios_router, prefix="/api", tags=["Servicios"])

@app.get("/")
def root():
    return {"message": "API de Mecanica - Gestión de Clientes, Vehículos y Órdenes de Servicio"}

