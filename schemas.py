from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AttendanceRecords(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    date_dt: Any
    status: str
    created_at_dt: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    date_dt: Any
    status: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    employee_code: str
    created_at_dt: Optional[Any]=None


class ReadEmployees(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    employee_code: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    employee_id: Optional[int]=None
    date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=2)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: str = Field(..., max_length=100)
    employee_id: Optional[int]=None
    date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=2)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    user_id: Optional[int]=None
    name: str = Field(..., max_length=100)
    employee_code: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    name: str = Field(..., max_length=100)
    employee_code: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
