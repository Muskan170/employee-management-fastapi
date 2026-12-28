from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    name: str
    department: str
    salary: float
    internal_notes: str

class EmployeeResponse(BaseModel):
    id: str
    name: str
    department: str
    salary: float