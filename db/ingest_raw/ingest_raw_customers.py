import psycopg
import csv 
from db_url import db_url 




raw_batch_insert:str="""
 INSERT INTO raw.customers  (customer_id,full_name,city,email,sign_up_date,updated_at) values
  (%s,%s,%s,%s,%s,%s);
                 """
get_latest_watermark:str="""
 SELECT customer_id,updated_at  
 from raw.customers 
 order by (updated_at,customer_id)desc 
 limit 1;
               """
insert_watermark:str="""
  INSERT INTO raw.watermarks (table_name,last_id,last_timestamp)
   values ('customers',%s,%s) 
   on conflict (table_name) do update 
   set last_id=excluded.last_id , 
   last_timestamp=excluded.last_timestamp;
     """
def load_raw_customer_batches(batch_size=20):
    with open("/home/yazid/elt_warehouse/data/customers.csv","r",encoding="utf-8") as f:
        data=csv.DictReader(f)
        batch=[]
        for row in data:
            batch.append((row["customer_id"],row["full_name"],row["email"],row["city"],row["signup_date"],row["updated_at"]))
            if (len(batch)==batch_size):
                yield batch 
                batch=[]
        if batch:
            yield batch 

def ingest_raw_customer_batches(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for batch in load_raw_customer_batches():
                cur.executemany(raw_batch_insert,batch)
                cur.execute(get_latest_watermark)
                row=cur.fetchone()
                cur.execute(insert_watermark,row)
    print("Successfuly ingested rows!")            
     


if __name__=="__main__":
    ingest_raw_customer_batches()
