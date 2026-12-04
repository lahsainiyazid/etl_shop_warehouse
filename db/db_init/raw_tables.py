import psycopg 
from db_url import db_url 



raw_customers:str="""
 CREATE TABLE IF NOT EXISTS raw.customers
  (customer_id text, 
   full_name text ,
   email text , 
   city text ,
   sign_up_date text ,
   updated_at text) 
    """
raw_orders:str="""
  CREATE TABLE IF NOT EXISTS raw.orders 
   (order_id text ,
   customer_id text , 
   product_id text,
   quantity text, 
   order_date text , 
   status text, 
   updated_at text) 
    """
raw_products:str="""
  CREATE TABLE IF NOT EXISTS raw.products 
  (product_id text , 
  name text , 
  category text , 
  unit_price text ) 
    """
raw_watermark:str="""
   CREATE TABLE IF NOT EXISTS raw.watermarks 
   (table_name text primary key ,
    last_id text,
    last_timestamp timestamp ,
    processed_at timestamp default now());
    """


def create_raw_tables(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(raw_customers)
            cur.execute(raw_orders)
            cur.execute(raw_products)
            cur.execute(raw_watermark)

if __name__=="__main__":
    create_raw_tables()
