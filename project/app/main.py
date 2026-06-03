from fastapi import FastAPI
from api.todo import router as todo_router
from api.history import router as history_router
from core.base import Base
from core.database import engine
app = FastAPI()


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(history_router,tags=["history"])