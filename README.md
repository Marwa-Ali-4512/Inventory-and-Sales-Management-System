\# Inventory and Sales Management System



A Python-based Inventory and Sales Management System developed using Object-Oriented Programming (OOP) principles and SQLite database.



\## Features



\- \*\*Product Management:\*\* Add, view, update, and delete products. Manage product prices and stock quantities.

\- \*\*Customer Management:\*\* Add, view, update, and delete customer records.

\- \*\*Supplier Management:\*\* Add and view supplier records.

\- \*\*Order Management:\*\* Create customer orders, calculate total amounts, and automatically update product stock.

\- \*\*Payment Management:\*\* Record payments and check remaining order balances.

\- \*\*Database Management:\*\* Store and manage records using an SQLite database.



\## Technologies Used



\- Python

\- SQLite

\- Object-Oriented Programming (OOP)

\- SQL



\## Project Structure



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

│   ├── product\_service.py

│   ├── customer\_service.py

│   ├── supplier\_service.py

│   ├── order\_service.py

│   └── payment\_service.py

│

├── tests/

│   ├── test\_product\_service.py

│   ├── test\_customer\_service.py

│   ├── test\_supplier\_service.py

│   ├── test\_order\_service.py

│   └── test\_payment\_service.py

│

├── main.py

└── README.md

```



\## How to Run



1\. Clone the repository:



```bash

git clone <repository-url>

```



2\. Open the project directory:



```bash

cd "Inventory and Sales Management system"

```



3\. Run the application:



```bash

python main.py

```



The SQLite database and required tables are initialized when the application starts.





\## Project Purpose



This project was developed to practice Object-Oriented Programming concepts and understand how Python applications interact with databases.



It provides practical experience with classes, objects, encapsulation, modular programming, database operations, and service-based application structure.

