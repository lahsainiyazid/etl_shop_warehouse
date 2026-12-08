import psycopg 
from db_url import db_url 


create_view:str="""
 CREATE or replace view marts.num_orders as 
 select count(distinct(order_id)) as num_orders from staging.orders;
          """
select_view:str="""
 select num_orders from marts.num_orders; 
          """

def num_orders(url=db_url)->int|None:
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_view,select_view):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]




if __name__=="__main__":
    print("The number of orders is :")
    print(num_orders())
