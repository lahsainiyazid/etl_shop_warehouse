import psycopg
import csv  
from db_url import db_url 


raw_orders_query:str="""
   INSERT INTO raw.orders (order_id,customer_id,product_id,quantity,order_date,status,updated_at)
   values (%s,%s,%s,%s,%s,%s,%s) 
   ON CONFLICT (order_id) DO NOTHING;
    """
raw_orders_watermark_query="""
   insert into raw.watermarks  (table_name,last_id,last_timestamp)values (%s,%s,%s)
   ON CONFLICT (table_nothing) DO UPDATE;
    """


def ingest_raw_orders(url=db_url):
    with open("/home/yazid/elt_warehouse/data/orders.csv","r",encoding="utf-8") as  f:
        data=csv.DictReader(f)
        rows=[(row["order_id"],row["customer_id"],
                row["product_id"],row["quantity"],
               row["order_date"],row["status"],
               row["updated_at"])
              for row in data]
        with psycopg.connect(url) as conn:
            with conn.cursor() as cur:
                cur.executemany(raw_orders_query,rows)
                cur.execute("""
                SELECT order_id,order_date 
                 from raw.orders 
                 order by (order_date,order_id) desc 
                 limit 1;""")
                last_timestamp,last_id=cur.fetchone()
                cur.execute(raw_orders_watermark_query,("orders",last_id,last_timestamp))
                

    print("Successfuly ingested data!")     


def ingest_raw_products():
    pass 

def ingest_raw_customers():
    pass


if __name__=="__main__":
    ingest_raw_orders()
