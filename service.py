from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return None
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            return None


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    personal_data: str = raw_data.personal_data
    company_id: int = raw_data.company_id

    record_to_be_added = {
        "name": name,
        "company_id": company_id,
        "contact_info": contact_info,
        "personal_data": personal_data,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    personal_data: str = raw_data.personal_data
    company_id: int = raw_data.company_id

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "company_id": company_id,
            "customer_id": customer_id,
            "contact_info": contact_info,
            "personal_data": personal_data,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def put_customer_products_customer_product_id(
    db: Session, raw_data: schemas.PutCustomerProductsCustomerProductId
):
    customer_product_id: int = raw_data.customer_product_id
    customer_id: int = raw_data.customer_id
    product_id: int = raw_data.product_id
    date_of_interest_purchase: datetime.date = raw_data.date_of_interest_purchase

    query = db.query(models.CustomerProducts)
    query = query.filter(
        and_(models.CustomerProducts.customer_product_id == customer_product_id)
    )
    customer_products_edited_record = query.first()

    if customer_products_edited_record:
        for key, value in {
            "product_id": product_id,
            "customer_id": customer_id,
            "customer_product_id": customer_product_id,
            "date_of_interest_purchase": date_of_interest_purchase,
        }.items():
            setattr(customer_products_edited_record, key, value)

        db.commit()
        db.refresh(customer_products_edited_record)

        customer_products_edited_record = (
            customer_products_edited_record.to_dict()
            if hasattr(customer_products_edited_record, "to_dict")
            else vars(customer_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_products_edited_record": customer_products_edited_record},
    }
    return res


async def get_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name
    role: str = raw_data.role

    record_to_be_added = {"name": name, "role": role}
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def put_employees_employee_id(
    db: Session, raw_data: schemas.PutEmployeesEmployeeId
):
    employee_id: int = raw_data.employee_id
    name: str = raw_data.name
    role: str = raw_data.role

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "employee_id": employee_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def delete_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    details: str = raw_data.details
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id

    record_to_be_added = {
        "details": details,
        "customer_id": customer_id,
        "employee_id": employee_id,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def put_interactions_interaction_id(
    db: Session, raw_data: schemas.PutInteractionsInteractionId
):
    interaction_id: int = raw_data.interaction_id
    details: str = raw_data.details
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "details": details,
            "customer_id": customer_id,
            "employee_id": employee_id,
            "interaction_id": interaction_id,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def delete_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def get_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    details: str = raw_data.details

    record_to_be_added = {"name": name, "details": details}
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    record_to_be_added = {"name": name, "price": price, "description": description}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    details: str = raw_data.details

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "details": details,
            "company_id": company_id,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def delete_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def put_products_product_id(db: Session, raw_data: schemas.PutProductsProductId):
    product_id: int = raw_data.product_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "name": name,
            "price": price,
            "product_id": product_id,
            "description": description,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_customer_products(db: Session):

    query = db.query(models.CustomerProducts)

    customer_products_all = query.all()
    customer_products_all = (
        [new_data.to_dict() for new_data in customer_products_all]
        if customer_products_all
        else customer_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_products_all": customer_products_all},
    }
    return res


async def get_customer_products_customer_product_id(
    db: Session, customer_product_id: int
):

    query = db.query(models.CustomerProducts)
    query = query.filter(
        and_(models.CustomerProducts.customer_product_id == customer_product_id)
    )

    customer_products_one = query.first()

    customer_products_one = (
        (
            customer_products_one.to_dict()
            if hasattr(customer_products_one, "to_dict")
            else vars(customer_products_one)
        )
        if customer_products_one
        else customer_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_products_one": customer_products_one},
    }
    return res


async def post_customer_products(db: Session, raw_data: schemas.PostCustomerProducts):
    customer_id: int = raw_data.customer_id
    product_id: int = raw_data.product_id
    date_of_interest_purchase: datetime.date = raw_data.date_of_interest_purchase

    record_to_be_added = {
        "product_id": product_id,
        "customer_id": customer_id,
        "date_of_interest_purchase": date_of_interest_purchase,
    }
    new_customer_products = models.CustomerProducts(**record_to_be_added)
    db.add(new_customer_products)
    db.commit()
    db.refresh(new_customer_products)
    customer_products_inserted_record = new_customer_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_products_inserted_record": customer_products_inserted_record
        },
    }
    return res


async def delete_customer_products_customer_product_id(
    db: Session, customer_product_id: int
):

    query = db.query(models.CustomerProducts)
    query = query.filter(
        and_(models.CustomerProducts.customer_product_id == customer_product_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_products_deleted = record_to_delete.to_dict()
    else:
        customer_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_products_deleted": customer_products_deleted},
    }
    return res
