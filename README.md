# Inventory and Sales Management System

A Python-based Inventory and Sales Management System developed using Object-Oriented Programming (OOP) principles and SQLite database.

## Features

- **Product Management:** Add, view, update and delete products. Manage product prices and stock quantities.
- **Customer Management:** Add, view, update and delete customer records.
- **Supplier Management:** Add and view supplier records.
- **Order Management:** Create customer orders, calculate total amounts and automatically update product stock.
- **Payment Management:** Record payments and check remaining order balances.
- **Database Management:** Store and manage records using an SQLite database.

## Technologies Used

- Python
- SQLite
- Object-Oriented Programming (OOP)
- SQL

## Project Structure

```text
Inventory and Sales Management System/
│
├── database/
│   ├── database.py
│   └── schema.py
│
├── models/
│   ├── product.py
│   ├── customer.py
│   ├── supplier.py
│   ├── order.py
│   └── payment.py
│
├── services/
│   ├── product_service.py
│   ├── customer_service.py
│   ├── supplier_service.py
│   ├── order_service.py
│   └── payment_service.py
│
├── tests/
│   ├── test_product_service.py
│   ├── test_customer_service.py
│   ├── test_supplier_service.py
│   ├── test_order_service.py
│   └── test_payment_service.py
│
├── main.py
└── README.md
```


The SQLite database and required tables are initialized automatically when the application starts.

## Project Purpose

This project was developed to practice Object-Oriented Programming concepts and understand how Python applications interact with databases.

It provides practical experience with classes, objects, encapsulation, modular programming, database operations and service-based application structure.
