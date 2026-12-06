import psycopg 
from db_url import db_url 


staging_orders:str="""
    CREATE TABLE IF NOT EXISTS staging.orders
    (order_id integer primary key,
    customer_id integer references staging.customers(customer_id) not null ,
    product_id integer references staging.products(product_id) not null ,
    quantity integer not null ,
    order_date timestamp not null ,
    status text not null ,
    updated_at timestamp not null ,
    check (quantity>0),
    check (updated_at>=order_date),
    check (status in ('completed','pending','cancelled','unknown'))
    )
    """
staging_customers:str="""
      CREATE TABLE IF NOT EXISTS staging.customers
     (customer_id integer primary key , 
     full_name text not null ,
     email text not null ,
     signup_date timestamp not null , 
     updated_at timestamp not null, 
     check (updated_at>=signup_date));
      """
staging_products:str="""
       CREATE TABLE IF NOT EXISTS staging.products
       (product_id integer primary key ,
       name text not null ,
       category text not null ,
       unit_price numeric(14,2) not null ,
       check (unit_price>=0)
       );
      """
def create_staging_tables(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (staging_products,staging_customers,staging_orders):
                cur.execute(stmt)
    print("Successfuly created staging tables")
    






if __name__=="__main__":
    create_staging_tables()

