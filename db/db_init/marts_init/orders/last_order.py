import psycopg 
from db_url import db_url


view_query:str="""
  CREATE OR REPLACE VIEW marts.last_order 
  as select max(order_id) from staging.orders as last_order;
    """
select_query:str="""
 select last_order from marts.last_order;
    """

def last_order(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (view_query,select_query):
                cur.execute(stmt)
            row=cur.fetchone()
    return row[0]


if __name__=="__main__":
    print(last_order())
