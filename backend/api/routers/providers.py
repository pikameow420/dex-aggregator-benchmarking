from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from ...database import models
from ...database.db import get_db

router = APIRouter()

@router.get("/")
def get_all_provider_results(
    provider: Optional[str] = Query(None),
    limit: int = Query(100, le=1000),
    db_session: Session = Depends(get_db)
):
    """Get all provider results with optional filtering"""
    query = db_session.query(models.ProviderResult)
    if provider:
        query = query.filter(models.ProviderResult.provider == provider)
    
    results = query.limit(limit).all()
    return [
        {
            "id": result.id,
            "trade_id": result.trade_id,
            "provider": result.provider,
            "output_amount": result.output_amount,
            "elapsed_time": result.elapsed_time,
            "status_code": result.status_code,
            "error": result.error
        }
        for result in results
    ] 