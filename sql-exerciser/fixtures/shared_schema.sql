-- Shared Company Database Schema
-- Used by Ch05+ exercises and Ch12 mini-projects.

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
