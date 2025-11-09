from fastapi import FastAPI
from app.services.employee_service import employee

app = FastAPI(title="Employee Management API")

app.include_router(employee.router, prefix="/employees", tags=["Employees"])

