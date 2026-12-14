CREATE TABLE sales (id serial PRIMARY KEY, product text, region text, revenue numeric);
INSERT INTO sales(product,region,revenue) VALUES ('Laptop','East',1200),('Phone','West',800),('Laptop','West',1500);
CREATE ROLE reader LOGIN PASSWORD 'reader';
GRANT CONNECT ON DATABASE research TO reader;
GRANT USAGE ON SCHEMA public TO reader;
GRANT SELECT ON sales TO reader;
ALTER ROLE reader SET default_transaction_read_only = on;
