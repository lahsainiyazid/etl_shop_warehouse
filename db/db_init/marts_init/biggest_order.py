import psycopg
from db_url import db_url 


create_view:str="""
CREATE  OR REPLACE VIEW  marts.biggest_order 
as select 
max (quantity) as max_quantity
from 
staging.orders;
"""
select_view:str="""
 select max_quantity from marts.biggest_order;
          """
def biggest_order(url=db_url)->int|None:
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur :
            cur.execute(create_view)
            cur.execute(select_view)
            row=cur.fetchone()
            return row[0]

if __name__=="__main__":
    print("Our biggest order is:")
    print(biggest_order())
