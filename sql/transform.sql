create schema if not exists mart;

drop table if exists mart.sales;

create table mart.sales as
select o.order_id, c.name, c.city, p.title as product, o.quantity, o.quantity * p.price as total
from raw.orders o
join raw.customers c on o.customer_id = c.customer_id
join raw.products p on o.product_id = p.product_id;

select * from mart.sales
