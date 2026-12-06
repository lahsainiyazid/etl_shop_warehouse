import psycopg 
from db_url import db_url 




    def clean_order_id(url=db_url):
        with psycopg.connect(url) as conn:
            cur.execute("""
            SELECT customer_id as befpre ,cast(NULLIF(TRIM(order_id),''))
            """)
def clean_customer_id(url=db_url):
    with psycopg.connect(url) as conn:
        cur.execute("""
        SELECT customer_id as before ,cast(NULLIF(TRIM(customer_id),'')) as numeric(14,2)
        from raw.orders
        limit 10;
        """)
        rows=cur.fetchall()
        print(rows)



def clean_status(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT status as before,LOWER(NULLIF(trim(status),'')) as after  
            from raw.orders
            limit 10;
                        """)
            rows=cur.fetchall()
            print(rows)
def clea

if __name__=="__main__":
    clean_customer_id()
    clean_email()

