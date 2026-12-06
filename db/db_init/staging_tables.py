import psycopg 
from db_url import db_url 





orders_table:str="""
 DROP TABLE IF EXISTS staging.orders cascade 
  CREATE TABLE IF NOT EXISTS staging.orders as 
  select distinct on (order_id)
  order_id::int 
  customer_id::int 
  product_id::int 
  quantity::numeric 
  order_date::timestamp 
  coalesce(NULLIF(TRIM(status,'')),'unknown') as status 
  updated_at::timestamp 
  alter table 
  add primary key (order_id),
  alter customer_id set not null 
  add check (quanity>=0)
  add check (status in ('completed','pending','cancelled','unknown'));
    """
customers_table:str="""
 DROP TABLE IF EXISTS staging.customers  cascade 
 CREATE TABLE IF NOT EXISTS staging.customer as 
 select distinct on (customer_id)
 customer_id::integer,
 coalesce(NULLIF(TRIM('full_name'),''),unknown) as full_name 
 coalesce(NULLIF(TRIM('full_name'),''),unknown) as email 
 coalesce(NULLIF(TRIM(lower('city')),''),unknown) as city 
 signup_date::timestamp 
 updated_at::timestamp 
 alter table 
 add primary key customer_id 
    """
def create_staging_tables():
    with psycopg.connect() as conn:
        with conn.cursor() as cur:
            for stmt in ():
                cur.execute(stmt)
    print("Successfuly created staging tables!")            






if __name__=="__main__":
    create_staging_tables()

