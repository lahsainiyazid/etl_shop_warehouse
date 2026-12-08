import psycopg 
from db_url import db_url 

create_view:str="""
      CREATE OR REPLACE view marts.cities 
      as select city,count(city) as city_count from staging.customers  
      group by city 
      order by city_count desc
      ;
        """
select_view:str="""
  select city,city_count from marts.cities;
    """


def customer_cities(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_view,select_view):
                cur.execute(stmt)
            rows=cur.fetchall()
        if (rows==None):
            raise Exception("No cities found in the db")
    return rows




if __name__=="__main__":
    print(customer_cities())
