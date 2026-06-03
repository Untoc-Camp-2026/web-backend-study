from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from models.history import History
from schemas.history import (
    HistoryCreate, HistoryUpdate, HistoryResponse,
)

from core.database import get_db

router = APIRouter()

@router.post("/histories", response_model=HistoryResponse, status_code=status.HTTP_201_CREATED)
async def create_history(history: HistoryCreate, db: AsyncSession = Depends(get_db)):
    return db_history

@router.get("/histories", response_model=List[HistoryResponse])
async def get_histories(db: AsyncSession = Depends(get_db)):
    stmt = 
    result = await db.execute(stmt)
    return result.scalars().all()

@router.put("/histories/{history_id}", response_model=HistoryResponse)
async def update_history(history_id: int, history: HistoryUpdate, db: AsyncSession = Depends(get_db)):
    stmt =
    result = await db.execute(stmt)
    db_history = result.scalars().first()

    return db_history

@router.delete("/histories/{history_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_history(history_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(History).where(History.id == history_id)
    result = await db.execute(stmt)
    db_history = result.scalars().first()
    
    if not db_history:
        raise HTTPException(status_code=404, detail="연혁을 찾을 수 없습니다.")
    
    return None