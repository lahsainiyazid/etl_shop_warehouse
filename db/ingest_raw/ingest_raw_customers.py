import psycopg
import csv 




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
    pass 

def ingest_raw_customer_batches():
    pass 


if __name__=="__main__":
    for batch in load_raw_customer_batches():
        print(len(batch))
