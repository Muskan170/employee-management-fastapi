from fastapi import APIRouter, status, HTTPException, Depends

from app.auth.dependencies import get_current_user
from app.models.employee import EmployeeCreate, EmployeeResponse

from app.services.employee_service import (
    get_all_employees,
    create_employee,
    modify_employee,
    remove_employee,
)
from pymongo.errors import PyMongoError

router = APIRouter()

@router.get("/employees", response_model=list[EmployeeResponse])
def get_employees(current_user: dict = Depends(get_current_user)):
    try:
        return get_all_employees()
    except PyMongoError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal database error occurred")

@router.post("/employees", status_code=status.HTTP_201_CREATED, response_model=EmployeeResponse)
def add_employee(emp: EmployeeCreate, current_user: dict = Depends(get_current_user)):
    try:
        return create_employee(emp)
    except PyMongoError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal database error occurred")

@router.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: str, emp: EmployeeCreate, current_user: dict = Depends(get_current_user)):
    try:
        employee = modify_employee(employee_id, emp)

        if employee is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found"
            )
        return employee
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except PyMongoError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal database error occurred")

@router.delete("/employees/{employee_id}")
def delete_employee(employee_id: str, current_user: dict = Depends(get_current_user)):
    try:
        employee = remove_employee(employee_id)

        if employee is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found"
            )
        return employee
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except PyMongoError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal database error occurred")