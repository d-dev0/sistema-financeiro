from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, extract, case
from typing import List, Optional
from datetime import datetime
from app import models, schemas, auth
from app.database import get_db

router = APIRouter(prefix="/summary", tags=["summary"])


@router.get("/monthly", response_model=List[schemas.MonthlySummary])
def get_monthly_summary(
    year: Optional[int] = None,
    month: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Obtém resumo mensal das transações"""
    query = db.query(
        extract('year', models.Transaction.transaction_date).label('year'),
        extract('month', models.Transaction.transaction_date).label('month'),
        func.sum(
            case(
                (models.Transaction.type == models.TransactionType.INCOME, models.Transaction.amount),
                else_=0
            )
        ).label('total_income'),
        func.sum(
            case(
                (models.Transaction.type == models.TransactionType.EXPENSE, models.Transaction.amount),
                else_=0
            )
        ).label('total_expense'),
        func.count(models.Transaction.id).label('transaction_count')
    ).filter(
        models.Transaction.user_id == current_user.id
    )
    
    # Aplica filtros de data antes do GROUP BY
    if year:
        query = query.filter(extract('year', models.Transaction.transaction_date) == year)
    if month:
        query = query.filter(extract('month', models.Transaction.transaction_date) == month)
    
    query = query.group_by(
        extract('year', models.Transaction.transaction_date),
        extract('month', models.Transaction.transaction_date)
    )
    
    results = query.all()
    
    summaries = []
    for result in results:
        balance = float(result.total_income or 0) - float(result.total_expense or 0)
        summary = schemas.MonthlySummary(
            month=int(result.month),
            year=int(result.year),
            total_income=float(result.total_income or 0),
            total_expense=float(result.total_expense or 0),
            balance=balance,
            transaction_count=int(result.transaction_count or 0)
        )
        summaries.append(summary)
    
    return summaries


@router.get("/current-month", response_model=schemas.MonthlySummary)
def get_current_month_summary(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Obtém resumo do mês atual"""
    now = datetime.now()
    current_year = now.year
    current_month = now.month
    
    result = db.query(
        func.sum(
            case(
                (models.Transaction.type == models.TransactionType.INCOME, models.Transaction.amount),
                else_=0
            )
        ).label('total_income'),
        func.sum(
            case(
                (models.Transaction.type == models.TransactionType.EXPENSE, models.Transaction.amount),
                else_=0
            )
        ).label('total_expense'),
        func.count(models.Transaction.id).label('transaction_count')
    ).filter(
        models.Transaction.user_id == current_user.id,
        extract('year', models.Transaction.transaction_date) == current_year,
        extract('month', models.Transaction.transaction_date) == current_month
    ).first()
    
    total_income = float(result.total_income or 0)
    total_expense = float(result.total_expense or 0)
    balance = total_income - total_expense
    
    return schemas.MonthlySummary(
        month=current_month,
        year=current_year,
        total_income=total_income,
        total_expense=total_expense,
        balance=balance,
        transaction_count=int(result.transaction_count or 0)
    )
