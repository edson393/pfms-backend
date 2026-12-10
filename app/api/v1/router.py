from fastapi import APIRouter

from app.api.v1 import (
    auth,
    users,
    transactions,
    budgets,
    savings,
    investments,
    debts,
    goals,
    journal,
)

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(transactions.router)
api_router.include_router(budgets.router)
api_router.include_router(savings.router)
api_router.include_router(investments.router)
api_router.include_router(debts.router)
api_router.include_router(goals.router)
api_router.include_router(journal.router)
