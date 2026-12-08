import psycopg
from db_url import db_url 

create_view:str="""
  CREATE OR REPLACE view marts.first_customer 
  as select * from staging.customers 
  order by sign_up_date asc 
  limit 1;
    """
select_view:str="""
  select * from marts.first_customer;
    """



def first_customer(url=db_url)->list:
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_view,select_view):
                cur.execute(stmt)
            rows=cur.fetchall()
            if (rows==None):
                raise Exception("No valid rows found!")
    return rows




if __name__=="__main__":
    print(first_customer())
