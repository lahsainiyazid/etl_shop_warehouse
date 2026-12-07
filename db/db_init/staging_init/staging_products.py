import psycopg
from db_url import db_url 

drop_table:str="""
   DROP TABLE IF EXISTS staging.products;
        """
create_table:str=r"""
  CREATE TABLE IF NOT EXISTS staging.products 
  as select 
  product_id::integer as product_id , 
  name::text  as name ,
  category::text  as category ,
  lower(trim(replace((regexp_replace(unit_price,'mad','','gi')),',','.')))::numeric as unit_price
  from raw.products
  ;
    """
alter_table:str="""
  ALTER TABLE staging.products  
  add constraint product_pk
  primary key (product_id), 
  add constraint check_price 
  check (unit_price>=0);
    """

def init_staging_products(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur :
            for stmt in (drop_table,create_table,alter_table):
                cur.execute(stmt)



if __name__=="__main__":
    init_staging_products()
