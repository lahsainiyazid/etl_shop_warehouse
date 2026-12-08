import psycopg
from db_url import db_url 

latest_customer_view="""
 CREATE OR REPLACE VIEW marts.latest_customer as 
 select max(sign_up_date) as last_signup from staging.customers;
"""
latest_customer_query="""
 select last_signup as last_customer 
 from marts.latest_customer
    """

def get_latest_customer(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (latest_customer_view,latest_customer_query):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]
if __name__=="__main__":
    print(get_latest_customer())
