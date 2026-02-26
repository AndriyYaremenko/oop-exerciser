"""Shared test helpers for SQL exerciser tests."""

import sqlite3


def get_student_sql(path):
    """Read .sql file, strip comment-only lines, return executable SQL."""
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    lines = [l for l in content.splitlines()
             if l.strip() and not l.strip().startswith("--")]
    return "\n".join(lines).strip()


def create_db():
    """Fresh in-memory SQLite database with FK enforcement."""
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def setup_employees(cursor):
    """Standard 6-row employees table used in Ch01-04."""
    cursor.executescript("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary INTEGER NOT NULL,
            hire_date TEXT NOT NULL
        );
        INSERT INTO employees VALUES (1, 'Alice Johnson', 'Engineering', 95000, '2020-03-15');
        INSERT INTO employees VALUES (2, 'Bob Smith', 'Marketing', 65000, '2019-07-01');
        INSERT INTO employees VALUES (3, 'Carol Williams', 'Engineering', 92000, '2021-01-10');
        INSERT INTO employees VALUES (4, 'David Brown', 'Sales', 70000, '2018-11-20');
        INSERT INTO employees VALUES (5, 'Eve Davis', 'Marketing', 72000, '2022-05-05');
        INSERT INTO employees VALUES (6, 'Frank Wilson', 'Engineering', 98000, '2017-09-30');
    """)


def setup_company_db(cursor):
    """Company DB with employees, departments, and projects for Ch05-06."""
    cursor.executescript("""
        CREATE TABLE departments (
            id INTEGER PRIMARY KEY,
            department_name TEXT NOT NULL,
            budget INTEGER NOT NULL
        );
        INSERT INTO departments VALUES (1, 'Engineering', 500000);
        INSERT INTO departments VALUES (2, 'Marketing', 200000);
        INSERT INTO departments VALUES (3, 'Sales', 150000);
        INSERT INTO departments VALUES (4, 'HR', 100000);

        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department_id INTEGER,
            salary INTEGER NOT NULL,
            manager_id INTEGER,
            hire_date TEXT NOT NULL,
            FOREIGN KEY (department_id) REFERENCES departments(id),
            FOREIGN KEY (manager_id) REFERENCES employees(id)
        );
        INSERT INTO employees VALUES (1, 'Alice Johnson', 1, 95000, NULL, '2020-03-15');
        INSERT INTO employees VALUES (2, 'Bob Smith', 2, 65000, 1, '2019-07-01');
        INSERT INTO employees VALUES (3, 'Carol Williams', 1, 92000, 1, '2021-01-10');
        INSERT INTO employees VALUES (4, 'David Brown', 3, 70000, 1, '2018-11-20');
        INSERT INTO employees VALUES (5, 'Eve Davis', 2, 72000, 2, '2022-05-05');
        INSERT INTO employees VALUES (6, 'Frank Wilson', 1, 98000, 1, '2017-09-30');
        INSERT INTO employees VALUES (7, 'Grace Lee', NULL, 60000, 2, '2023-01-15');

        CREATE TABLE projects (
            id INTEGER PRIMARY KEY,
            project_name TEXT NOT NULL,
            department_id INTEGER,
            lead_id INTEGER,
            budget INTEGER NOT NULL,
            FOREIGN KEY (department_id) REFERENCES departments(id),
            FOREIGN KEY (lead_id) REFERENCES employees(id)
        );
        INSERT INTO projects VALUES (1, 'Project Alpha', 1, 1, 100000);
        INSERT INTO projects VALUES (2, 'Project Beta', 1, 3, 75000);
        INSERT INTO projects VALUES (3, 'Campaign X', 2, 2, 50000);
        INSERT INTO projects VALUES (4, 'Sales Push', 3, 4, 30000);
    """)


def setup_products(cursor):
    """Products table for Ch07 (data modification exercises)."""
    cursor.executescript("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT NOT NULL,
            in_stock INTEGER NOT NULL DEFAULT 1
        );
        INSERT INTO products VALUES (1, 'Laptop', 999.99, 'Electronics', 1);
        INSERT INTO products VALUES (2, 'Desk Chair', 249.99, 'Furniture', 1);
        INSERT INTO products VALUES (3, 'Notebook', 5.99, 'Office', 1);
        INSERT INTO products VALUES (4, 'Monitor', 399.99, 'Electronics', 0);
    """)


def setup_sales(cursor):
    """Sales table for Ch11 (window functions)."""
    cursor.executescript("""
        CREATE TABLE sales (
            id INTEGER PRIMARY KEY,
            employee_id INTEGER NOT NULL,
            sale_date TEXT NOT NULL,
            amount REAL NOT NULL,
            region TEXT NOT NULL
        );
        INSERT INTO sales VALUES (1, 1, '2024-01-05', 1500.00, 'North');
        INSERT INTO sales VALUES (2, 2, '2024-01-10', 2300.00, 'South');
        INSERT INTO sales VALUES (3, 1, '2024-01-15', 1800.00, 'North');
        INSERT INTO sales VALUES (4, 3, '2024-01-20', 3100.00, 'East');
        INSERT INTO sales VALUES (5, 2, '2024-02-01', 2100.00, 'South');
        INSERT INTO sales VALUES (6, 1, '2024-02-10', 1700.00, 'North');
        INSERT INTO sales VALUES (7, 3, '2024-02-15', 2900.00, 'East');
        INSERT INTO sales VALUES (8, 4, '2024-02-20', 1200.00, 'West');
        INSERT INTO sales VALUES (9, 2, '2024-03-01', 2500.00, 'South');
        INSERT INTO sales VALUES (10, 1, '2024-03-10', 1900.00, 'North');
        INSERT INTO sales VALUES (11, 3, '2024-03-15', 3300.00, 'East');
        INSERT INTO sales VALUES (12, 4, '2024-03-20', 1400.00, 'West');
        INSERT INTO sales VALUES (13, 1, '2024-04-05', 2000.00, 'North');
        INSERT INTO sales VALUES (14, 2, '2024-04-10', 2700.00, 'South');
        INSERT INTO sales VALUES (15, 3, '2024-04-15', 3500.00, 'East');
    """)


def setup_library_db(cursor):
    """Library DB for Ch12 mini-project."""
    cursor.executescript("""
        CREATE TABLE books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            genre TEXT NOT NULL,
            published_year INTEGER NOT NULL
        );
        INSERT INTO books VALUES (1, 'The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', 1925);
        INSERT INTO books VALUES (2, 'To Kill a Mockingbird', 'Harper Lee', 'Fiction', 1960);
        INSERT INTO books VALUES (3, 'Clean Code', 'Robert C. Martin', 'Technology', 2008);
        INSERT INTO books VALUES (4, 'Design Patterns', 'Gang of Four', 'Technology', 1994);
        INSERT INTO books VALUES (5, 'The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 1937);

        CREATE TABLE members (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            join_date TEXT NOT NULL
        );
        INSERT INTO members VALUES (1, 'Alice', '2023-01-15');
        INSERT INTO members VALUES (2, 'Bob', '2023-03-20');
        INSERT INTO members VALUES (3, 'Carol', '2023-06-10');

        CREATE TABLE loans (
            id INTEGER PRIMARY KEY,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            loan_date TEXT NOT NULL,
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books(id),
            FOREIGN KEY (member_id) REFERENCES members(id)
        );
        INSERT INTO loans VALUES (1, 1, 1, '2024-01-10', '2024-01-24');
        INSERT INTO loans VALUES (2, 3, 1, '2024-02-01', '2024-02-15');
        INSERT INTO loans VALUES (3, 2, 2, '2024-01-15', '2024-02-01');
        INSERT INTO loans VALUES (4, 5, 2, '2024-03-01', NULL);
        INSERT INTO loans VALUES (5, 1, 3, '2024-02-10', '2024-02-25');
        INSERT INTO loans VALUES (6, 3, 2, '2024-03-15', NULL);
    """)


def setup_hierarchy_db(cursor):
    """Employee hierarchy for CTE exercise in Ch12."""
    cursor.executescript("""
        CREATE TABLE org (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            title TEXT NOT NULL,
            manager_id INTEGER,
            FOREIGN KEY (manager_id) REFERENCES org(id)
        );
        INSERT INTO org VALUES (1, 'Alice', 'CEO', NULL);
        INSERT INTO org VALUES (2, 'Bob', 'VP Engineering', 1);
        INSERT INTO org VALUES (3, 'Carol', 'VP Sales', 1);
        INSERT INTO org VALUES (4, 'David', 'Senior Engineer', 2);
        INSERT INTO org VALUES (5, 'Eve', 'Engineer', 2);
        INSERT INTO org VALUES (6, 'Frank', 'Sales Lead', 3);
        INSERT INTO org VALUES (7, 'Grace', 'Sales Rep', 6);
        INSERT INTO org VALUES (8, 'Hank', 'Junior Engineer', 4);
    """)
