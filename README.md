# Inventory Management System

**Internship Project – Data Alcott Systems**

- **Task ID:** PY-LG-001
- **Student Code:** DAS-LG-001
- **Project Domain:** Logistics Inventory Management

## 1. Project Overview

The Inventory Management System is a web-based application developed using Python and Django to manage products, suppliers, categories, stock levels and inventory transactions.

It helps businesses maintain accurate inventory records, monitor stock availability and generate reports.

## 2. Technologies Used

- Python
- Django 5.2
- MySQL
- HTML and CSS
- JavaScript
- ReportLab (PDF Reports)
- OpenPyXL (Excel Reports)

## 3. Main Features

- Product management (Add, Edit and Delete)
- Category management
- Supplier management
- Stock quantity tracking
- Low-stock alerts
- Purchase order management
- Sales order management
- Automatic stock updates
- Stock movement history
- Inventory reports and analytics
- Export reports to Excel and PDF
- Django Admin Panel

## 4. Database

The project uses MySQL with the database name `inventory_db`.

Main database models include:

- Product
- Category
- Supplier
- StockMovement
- PurchaseOrder
- SalesOrder

## 5. Project Structure

```text
InventoryManagementSystem/
│
├── inventory/
├── inventory_project/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/akankshajagdale09/Inventory-Management-System.git
```

2. Open the project folder.

3. Create and activate a virtual environment:

```bash
py -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

5. Configure your private `.env` file with the required Django and MySQL settings.

6. Apply migrations:

```bash
py manage.py migrate
```

7. Start the development server:

```bash
py manage.py runserver
```

8. Open the application:

`http://127.0.0.1:8000/`

## 7. Project Repository

GitHub: https://github.com/akankshajagdale09/Inventory-Management-System

## 8. Conclusion

This project demonstrates the practical implementation of a Django-based inventory management application with MySQL database integration, stock tracking, order management and report generation.