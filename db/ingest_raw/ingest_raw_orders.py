import csv
import psycopg
from db_url import db_url 
def load_order_batches(batch_size:int=100):
    with open("/home/yazid/elt_warehouse/data/orders.csv","r",encoding="utf-8") as f:
        data=csv.DictReader(f)
        batch=[]
        for row in data:
            batch.append((row["order_id"],row["customer_id"],row["product_id"],row["quantity"],
                          row["order_date"],row["status"],row["updated_at"]))
            if (len(batch)==batch_size):
                yield batch
                batch=[]
        if batch:
            yield batch 


raw_orders_query:str="""
   INSERT INTO  raw.orders (order_id,customer_id,product_id,quantity,order_date,status,updated_at) 
   values (%s,%s,%s,%s,%s,%s,%s);
        """
fetch_watermark_query:str="""
 SELECT order_id,updated_at
 from 
 raw.orders 
 order by (updated_at,order_id) desc 
 limit 1;
"""
raw_watermarks_query:str="""

      INSERT INTO raw.watermarks (table_name,last_id,last_timestamp)
      values 
      ('orders',%s,%s)
      ON CONFLICT (table_name) do update 
      set last_id=EXCLUDED.last_id,
      last_timestamp=EXCLUDED.last_timestamp; 
        """
def ingest_raw_orders_batches(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for batch in load_order_batches():
                cur.executemany(raw_orders_query,batch)
                cur.execute(fetch_watermark_query)
                row=cur.fetchone()
                cur.execute(raw_watermarks_query,row)
    print("Successfuly ingested orders into table!")



if __name__=="__main__":
    ingest_raw_orders_batches()
