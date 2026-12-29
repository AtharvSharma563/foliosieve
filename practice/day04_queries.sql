-- Count, sum and average of totals above 100
SELECT COUNT(*), SUM(total), AVG(total)
FROM invoices
WHERE total > 100;

-- Vendor 2 invoices with total 300 or more
SELECT COUNT(*), SUM(total), AVG(total)
FROM invoices
WHERE vendor_id = 2 AND total >= 300;