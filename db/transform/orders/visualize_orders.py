import psycopg 
from db_url import db_url 


def select_all_orders(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders;
                        """)
            rows=cur.fetchall()
            print(rows)
            
def missing_values(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""SELECT * FROM raw.orders
            where   NULLIF(TRIM(order_id),'') is null
            or NULLIF(TRIM(customer_id),'') is null 
            or NULLIF(TRIM(product_id),'') is null 
            or NULLIF(TRIM(quantity),'') is null 
            or NULLIF(TRIM(order_date),'') is null 
            or NULLIF(TRIM(status),'') is null 
            or NULLIF(TRIM(updated_at),'') is null ;""")
            rows=cur.fetchall()
            print(rows)
def missing_id(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT  * from raw.orders 
            where NULLIF(TRIM(order_id),'') is NULL ;
                        """)
            rows=cur.fetchall()
            print(rows)
def missing_customer_id(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(customer_id),'') is NULL;
                        """)
            rows=cur.fetchall()
            print(rows)
def missing_product_id(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(product_id),'') is NULL;
                    """)
            rows=cur.fetchall()
            print(rows)
def missing_quantity(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(quantity),'') IS NULL;
                        """)
            rows=cur.fetchall()
            print(rows)
def missing_order_date(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(order_date),'') is NULL ;
                        """)
            rows=cur.fetchall()
            print(rows)
def missing_status(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(status),'') is NULL;
                        """)
            rows=cur.fetchall()
            print(rows)

def missing_updated_at(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT * FROM raw.orders 
            where NULLIF(TRIM(updated_at),'') is NULL;
                        """)
            rows=cur.fetchall()
            print(rows)
if __name__=="__main__":
    print("Rows with missing id:")
    missing_id()
    print("Rows with missig customer_id:")
    missing_customer_id()
    print("Rows with missing product_id")
    missing_product_id()
    print("Rows with missing quantities:")
    missing_quantity()
    print("Rows with missing order_dates:")
    missing_order_date()
    print("Rows with missing status:")
    missing_status()
    print("Rows with missing updated_at:")
    missing_updated_at()
