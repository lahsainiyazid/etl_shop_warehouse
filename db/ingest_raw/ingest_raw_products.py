import psycopg 
import csv 
from db_url import db_url 


insert_products_batch_query:str="""
        INSERT INTO raw.products (product_id,name,category,unit_price)
        VALUES (%s,%s,%s,%s);
     """
select_watermarks="""
  SELECT product_id from raw.products 
  order by product_id desc 
  limit 1;
    """
insert_watermarks="""
  insert into raw.watermarks (table_name,last_id) 
    VALUES ('products',%s)
    on conflict (table_name) do update 
    set last_id=EXCLUDED.last_id;
                    """          
def load_batches(batch_size=6):
    with open("/home/yazid/elt_warehouse/data/products.csv","r",encoding="utf-8") as f:
        data=csv.DictReader(f)
        batch=[]
        for row in data:
            batch.append((row["product_id"],row["name"],row["category"],row["unit_price"]))
            if (len(batch)==batch_size):
                yield batch 
                batch=[]
        if batch:
            yield batch

def ingest_products_batches(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for batch in load_batches():
                cur.executemany(insert_products_batch_query,batch)
                cur.execute(select_watermarks)
                row=cur.fetchone()
                cur.execute(insert_watermarks,row)
    print("Data successfuly ingested")            



if __name__=="__main__":
    ingest_products_batches()
