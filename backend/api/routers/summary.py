from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from ...database import models
from ...database.db import get_db

router = APIRouter()

@router.get("/latest")
def get_latest_summary(db_session: Session = Depends(get_db)):
    """Get win rate analysis for the latest benchmark run"""
    
    latest_run = db_session.query(models.BenchmarkRun).order_by(models.BenchmarkRun.id.desc()).first()
    if not latest_run:
        return {"error": "No benchmark runs found"}
    
    trades = db_session.query(models.TradeResult).filter(models.TradeResult.run_id == latest_run.id).all()
    if not trades:
        return {"error": "No trades found for the latest run"}
    
    # Calculate analytics
    provider_stats = {}
    total_trades = len(trades)
    
    # Initialize provider stats
    for trade in trades:
        for result in trade.provider_results:
            if result.provider not in provider_stats:
                provider_stats[result.provider] = {
                    "total_quotes": 0,
                    "successful_quotes": 0,
                    "wins": 0,
                    "total_response_time": 0.0,
                    "error_count": 0
                }
    
    # Count participations and calculate response times
    for trade in trades:
        for result in trade.provider_results:
            provider_stats[result.provider]["total_quotes"] += 1
            
            if result.output_amount and result.status_code == 200:
                provider_stats[result.provider]["successful_quotes"] += 1
                provider_stats[result.provider]["total_response_time"] += result.elapsed_time or 0
            else:
                provider_stats[result.provider]["error_count"] += 1
    
    # Determine winners for each trade
    for trade in trades:
        valid_results = [r for r in trade.provider_results if r.output_amount and r.status_code == 200]
        if valid_results:
            winner = max(valid_results, key=lambda x: float(x.output_amount) if x.output_amount else 0)
            provider_stats[winner.provider]["wins"] += 1
    
    # Calculate final metrics
    analytics = {}
    for provider, stats in provider_stats.items():
        analytics[provider] = {
            "total_quotes": stats["total_quotes"],
            "successful_quotes": stats["successful_quotes"],
            "error_count": stats["error_count"],
            "participation_rate": (stats["successful_quotes"] / total_trades * 100) if total_trades > 0 else 0,
            "win_rate": (stats["wins"] / stats["successful_quotes"] * 100) if stats["successful_quotes"] > 0 else 0,
            "average_response_time": (stats["total_response_time"] / stats["successful_quotes"]) if stats["successful_quotes"] > 0 else 0,
            "total_wins": stats["wins"]
        }
    
    return {
        "run_id": latest_run.id,
        "run_start_time": latest_run.start_time,
        "provider_stats": analytics,
    }

@router.get("/chain/{chain_name}")
def get_chain_summary(chain_name: str, db_session: Session = Depends(get_db)):
    """Get win rate analysis for a specific chain"""
    
    latest_run = db_session.query(models.BenchmarkRun).order_by(models.BenchmarkRun.id.desc()).first()
    if not latest_run:
        return {"error": "No benchmark runs found"}

    trades_on_chain = db_session.query(models.TradeResult).filter(
        models.TradeResult.run_id == latest_run.id,
        models.TradeResult.chain == chain_name
    ).all()

    if not trades_on_chain:
        return {"error": f"No trades found for chain: {chain_name}"}

    # Calculate analytics for the specific chain
    provider_stats = {}
    total_trades = len(trades_on_chain)
    
    # Initialize provider stats
    for trade in trades_on_chain:
        for result in trade.provider_results:
            if result.provider not in provider_stats:
                provider_stats[result.provider] = {
                    "total_quotes": 0,
                    "successful_quotes": 0,
                    "wins": 0,
                    "total_response_time": 0.0,
                    "error_count": 0
                }
    
    # Count participations and calculate response times
    for trade in trades_on_chain:
        for result in trade.provider_results:
            provider_stats[result.provider]["total_quotes"] += 1
            
            if result.output_amount and result.status_code == 200:
                provider_stats[result.provider]["successful_quotes"] += 1
                provider_stats[result.provider]["total_response_time"] += result.elapsed_time or 0
            else:
                provider_stats[result.provider]["error_count"] += 1

    # Determine winners for each trade
    for trade in trades_on_chain:
        valid_results = [r for r in trade.provider_results if r.output_amount and r.status_code == 200]
        if valid_results:
            winner = max(valid_results, key=lambda x: float(x.output_amount) if x.output_amount else 0)
            provider_stats[winner.provider]["wins"] += 1
            
    # Calculate final metrics
    analytics = {}
    for provider, stats in provider_stats.items():
        analytics[provider] = {
            "total_quotes": stats["total_quotes"],
            "successful_quotes": stats["successful_quotes"],
            "error_count": stats["error_count"],
            "participation_rate": (stats["successful_quotes"] / total_trades * 100) if total_trades > 0 else 0,
            "win_rate": (stats["wins"] / stats["successful_quotes"] * 100) if stats["successful_quotes"] > 0 else 0,
            "average_response_time": (stats["total_response_time"] / stats["successful_quotes"]) if stats["successful_quotes"] > 0 else 0,
            "total_wins": stats["wins"]
        }

    return {
        "run_id": latest_run.id,
        "chain": chain_name,
        "provider_stats": analytics
    } 