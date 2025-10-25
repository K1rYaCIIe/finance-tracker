from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json
import os

app = FastAPI(title="Budget Service", version="1.0.0")

# Модели данных
class Budget(BaseModel):
    category: str
    limit: float
    period: str  # monthly, weekly, daily

class Transaction(BaseModel):
    amount: float
    category: str
    date: str

class BudgetCheck(BaseModel):
    category: str
    spent: float
    limit: float
    remaining: float
    is_over_limit: bool

# "База данных" в памяти (для демо)
budgets_db = {}
transactions_db = {}

@app.get("/")
def read_root():
    return {"message": "Budget Service is running"}

@app.get("/budgets/{user_id}")
def get_budgets(user_id: str):
    return budgets_db.get(user_id, [])

@app.post("/budgets/{user_id}")
def create_budget(user_id: str, budget: Budget):
    if user_id not in budgets_db:
        budgets_db[user_id] = []
    budgets_db[user_id].append(budget.dict())
    return {"message": "Budget created", "budget": budget}

@app.get("/budgets/{user_id}/check")
def check_budgets(user_id: str):
    user_budgets = budgets_db.get(user_id, [])
    user_transactions = transactions_db.get(user_id, [])
    
    results = []
    for budget in user_budgets:
        category_spent = sum(
            t['amount'] for t in user_transactions 
            if t['category'] == budget['category']
        )
        
        result = BudgetCheck(
            category=budget['category'],
            spent=category_spent,
            limit=budget['limit'],
            remaining=budget['limit'] - category_spent,
            is_over_limit=category_spent > budget['limit']
        )
        results.append(result)
    
    return results

# Эндпоинт для добавления транзакций (для тестирования)
@app.post("/transactions/{user_id}")
def add_transaction(user_id: str, transaction: Transaction):
    if user_id not in transactions_db:
        transactions_db[user_id] = []
    transactions_db[user_id].append(transaction.dict())
    return {"message": "Transaction added"}