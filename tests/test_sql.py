"""Check the SQL examples and the variations in the review notes."""

import sqlite3
import unittest

from study import CASES, EXAMPLES, fixture, sql_results


class SqlTests(unittest.TestCase):
    def load(self, number):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript(fixture(number))
        return db, (EXAMPLES / CASES[number][0]).read_text(encoding="utf-8")

    def test_row_count_and_aggregate_value(self):
        db, query = self.load(9)
        rows, departments, count = sql_results(db, query)
        self.assertEqual((len(rows), len(departments)), (200, 3))
        self.assertEqual(count, [(1,)])
        by_student = query.replace("COUNT(DISTINCT dept)", "COUNT(*)")
        self.assertEqual(list(sql_results(db, by_student))[-1], [(100,)])

    def test_no_match_still_returns_one_row(self):
        db, query = self.load(9)
        db.execute("DELETE FROM student WHERE dept = '電算科'")
        self.assertEqual(list(sql_results(db, query))[-1], [(0,)])

    def test_two_nulls_form_one_distinct_row(self):
        db, query = self.load(9)
        db.execute("INSERT INTO student (dept) VALUES (NULL), (NULL)")
        _, departments, _ = sql_results(db, query)
        self.assertEqual((len(departments), departments.count((None,))), (4, 1))
        counts = "SELECT COUNT(DISTINCT dept), COUNT(dept), COUNT(*) FROM student"
        self.assertEqual(db.execute(counts).fetchone(), (3, 200, 202))

    def test_join_counts_two_employees_in_one_department(self):
        db, query = self.load(13)
        by_dept = query.replace("COUNT(*)", "COUNT(DISTINCT d.dept_id)")
        self.assertEqual(db.execute(query).fetchall(), [(2,)])
        self.assertEqual(db.execute(by_dept).fetchall(), [(1,)])

    def test_average_budget_only_matters_after_employee_moves(self):
        db, query = self.load(13)
        inclusive = query.replace(">", ">=")
        self.assertEqual(db.execute(inclusive).fetchall(), [(2,)])
        db.execute("UPDATE employee SET dept_id = 30 WHERE id = 3")
        self.assertEqual(db.execute(query).fetchall(), [(1,)])
        self.assertEqual(db.execute(inclusive).fetchall(), [(2,)])
