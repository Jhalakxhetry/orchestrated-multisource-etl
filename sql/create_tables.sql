create schema if not exists raw;

create table if not exists raw.customers (
    customer_id int, name text, city text
);

create table if not exists raw.products(
    product_id int, title text, price numeric
);

create table if not exists raw.orders (
    order_id int, customer_id int, product_id int, quantity int
);
