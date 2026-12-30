-- Day 05: GROUP BY with COUNT and SUM (written, not run)
--
-- Sample rows (id, vendor_id, total):
--   (1,2,400) (2,5,150) (3,2,100) (4,7,300) (5,5,250) (6,2,50)
--
-- Logical order: FROM first, then GROUP BY, then SELECT.

SELECT vendor_id,      -- the vendor for this group
       COUNT(*),       -- number of rows in this group
       SUM(total)      -- totals in this group added together
FROM invoices          -- start with all 6 rows
GROUP BY vendor_id;    -- rows with the same vendor_id form one group

-- Groups formed:
--   vendor 2: rows 1, 3, 6 -> count 3, sum 400+100+50 = 550
--   vendor 5: rows 2, 5    -> count 2, sum 150+250 = 400
--   vendor 7: row 4        -> count 1, sum 300
--
-- One result row per group. Row order is not guaranteed without ORDER BY.