SELECT id, total FROM invoices
WHERE total > 200
ORDER BY total DESC, id ASC
LIMIT 3; -- Final rows: (12, 900), (15, 900), (11, 400).

SELECT id, total FROM invoices
ORDER BY total ASC, id ASC
LIMIT 4;   --rows it should return are with id 14,11,13,12 with totals 150,400,400,900 respectively, id 15 with 900 will get excluded

SELECT id, total FROM invoices
ORDER BY total DESC, id ASC
LIMIT 2;   --rows it should return are id 22,24 and total 700 and 520 respectively