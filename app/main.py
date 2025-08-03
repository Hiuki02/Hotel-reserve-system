from fastapi import FastAPI
from app.database.connection import engine
from app.database.base import Base
from app.schemas.schemas import UserSchema  # Garante que o modelo é importado

from app.routes.routes import router

app = FastAPI()

# Cria as tabelas no banco (execute uma vez, depois use Alembic)
# Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
def read_root():
    return {"OK"}