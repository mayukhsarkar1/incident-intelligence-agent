SELECT cust_id, SUM(amount) AS revenue
FROM ingest.orders
GROUP BY cust_id
