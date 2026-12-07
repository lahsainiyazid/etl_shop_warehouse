import psycopg 
from db_url import db_url 

orders_table:str="""
 DROP TABLE IF EXISTS staging.orders cascade; 
  CREATE TABLE IF NOT EXISTS staging.orders as 
  select distinct on (order_id)
  order_id::int,
  nullif(trim(customer_id),'')::integer as customer_id , 
  nullif(trim(product_id),'')::integer as product_id,
  quantity::numeric, 
  order_date::timestamp, 
  coalesce(NULLIF(lower(TRIM(status)),''),'unknown') as status ,
  updated_at::timestamp 
  from raw.orders
  order by (order_id,updated_at) asc;
  alter table staging.orders 
  add primary key (order_id),
  add constraint fk_orders_customers foreign key (customer_id) references staging.customers(customer_id),
  alter column customer_id set not null ,
  add check (quantity>=0),
  add check (status in ('completed','pending','cancelled','unknown'));
    """
customers_table:str=r"""
 DROP TABLE IF EXISTS staging.customers  cascade; 
 CREATE TABLE IF NOT EXISTS staging.customers as 
 select distinct on (customer_id)
 customer_id::integer,
 coalesce(NULLIF(TRIM(full_name),''),'unknown') as full_name, 
 coalesce(NULLIF(TRIM(email),''),'unknown') as email ,
 coalesce(NULLIF(TRIM(lower(city)),''),'unknown') as city ,
 case when signup_date ~'^\d{2}\d{2}\d{2}$'
 then to_date(signup_date,YY/MM/DD)
 when signup_date()
 when signup_date ~'^\d{2}/\d{2}/\d{4}$'
 then to_date(signup_date,DD/MM/YYYY),
 to_date(updated_at,'YYYY/MM/DD') as updated_at  
 from raw.customers
 order by customer_id,updated_at asc ;
 alter table staging.customers 
 add primary key (customer_id),
 add check(sign_up_date<=updated_at);
    """
products_table:str="""
   DROP TABLE IF EXISTS staging.products cascade;
   CREATE TABLE IF NOT EXISTS staging.products as 
   select distinct on (product_id)
   product_id::integer,
   coalesce(NULLIF(TRIM(name),''),'unknown') as name,
   coalesce(NULLIF(TRIM (category),''),'unknown') as category, 
   replace(regexp_replace(unit_price,'mad','','gi'),',','.')::numeric as unit_price  
   from raw.products
   order by product_id asc;
   alter table staging.products 
    add primary key (product_id),
    add check (unit_price>=0)
    ;
    """
def create_staging_tables(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (products_table,customers_table,orders_table):
                cur.execute(stmt)
    print("Successfuly created staging tables!")            






if __name__=="__main__":
    create_staging_tables()

