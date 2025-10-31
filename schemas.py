from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    company_id: Optional[int]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    details: Optional[str]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None


class ReadInteractions(BaseModel):
    details: Optional[str]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class CustomerProducts(BaseModel):
    customer_id: Optional[int]=None
    product_id: Optional[int]=None
    date_of_interest_purchase: Optional[datetime.date]=None


class ReadCustomerProducts(BaseModel):
    customer_id: Optional[int]=None
    product_id: Optional[int]=None
    date_of_interest_purchase: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCustomerProductsCustomerProductId(BaseModel):
    customer_product_id: Optional[int]=None
    customer_id: Optional[int]=None
    product_id: Optional[int]=None
    date_of_interest_purchase: Optional[Any]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    details: Optional[str]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    details: Optional[str]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomerProducts(BaseModel):
    customer_id: Optional[int]=None
    product_id: Optional[int]=None
    date_of_interest_purchase: Optional[Any]=None

    class Config:
        from_attributes = True

