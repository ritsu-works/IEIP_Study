CREATE TABLE dept (dept_id INTEGER PRIMARY KEY, budget INTEGER NOT NULL);
CREATE TABLE employee (id INTEGER PRIMARY KEY, dept_id INTEGER REFERENCES dept);

INSERT INTO dept (dept_id, budget) VALUES (10, 100), (20, 300), (30, 200);
INSERT INTO employee (id, dept_id) VALUES (1, 10), (2, 20), (3, 20);
