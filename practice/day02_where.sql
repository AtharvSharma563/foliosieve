-- Written on paper; invoices table not created yet
SELECT * FROM invoices WHERE vendor_name = 'NORTH' AND total > 300;
SELECT * FROM invoices WHERE total BETWEEN 200 AND 1000;