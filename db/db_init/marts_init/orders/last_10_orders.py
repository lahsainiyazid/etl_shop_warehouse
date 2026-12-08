import psycopg 
from db_url import db_url 


create_view:str="""
 CREATE OR REPLACE VIEW marts.last_10_orders as 
 select order_id from staging.orders as last_10
 order by order_id desc 
 limit 10 ;
    """
select_view:str="""
 select order_id from marts.last_10_orders
 order by order_id desc;
    """

def last_10_orders(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_view,select_view):
                cur.execute(stmt)
            rows=cur.fetchall()
    return rows

if __name__=="__main__":
    rows=last_10_orders()
    for row in rows:
        print(row)
