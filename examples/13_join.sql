SELECT COUNT(*)
FROM employee AS e
JOIN dept AS d ON e.dept_id = d.dept_id
WHERE d.budget > (SELECT AVG(budget) FROM dept);
