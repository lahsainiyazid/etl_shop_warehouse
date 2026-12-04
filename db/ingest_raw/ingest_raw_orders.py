import psycyopg
import csv 
from csv import DictReader 
from db_url import db_url 




def ingest_raw_orders(url=db_url):
    with psycopg.conect(url) as conn:
        with conn.cursor() as cur:
            

def ingest_raw_products():
    pass 

def ingest_raw_customers():
    pass 
