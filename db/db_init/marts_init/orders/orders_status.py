import psycopg 
from db_url import db_url 



create_view:str="""
  CREATE OR REPLACE view marts.order_status 
  as select status,count(status) as occurences 
  from staging.orders 
  group by status 
  order by occurences desc; 
    """
select_view:str="""
  select status,occurences from marts.order_status 
  order by occurences desc;
    """
def order_status(url=db_url)->list[str]|None:
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_view,select_view):
                cur.execute(stmt)
            rows=cur.fetchall()
    if (rows==None):
       raise Exception("No rows were found!") 
    return rows




if __name__=="__main__":
    print(order_status())
