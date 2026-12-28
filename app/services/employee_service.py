from app.models.employee import EmployeeCreate

from app.repositories.employee_repository import find_all, insert, update, delete

def get_all_employees():
    return find_all()


def create_employee(emp: EmployeeCreate):
    employee_data = emp.model_dump()
    return insert(employee_data)

def modify_employee(employee_id: str, emp: EmployeeCreate):
    employee_data = emp.model_dump()
    return update(employee_id, employee_data)

def remove_employee(employee_id: str):
    return delete(employee_id)