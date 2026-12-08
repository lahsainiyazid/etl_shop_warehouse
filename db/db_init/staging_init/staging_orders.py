import psycopg 
from db_url import db_url


drop_table:str="""
   DROP TABLE IF EXISTS staging.orders;
    """
create_table:str=r"""
  CREATE TABLE IF NOT EXISTS staging.orders 
  as select 
  distinct on (order_id) 
  nullif(trim(order_id),'')::integer as order_id,
  nullif(trim(customer_id),'')::integer as customer_id,
  nullif(trim(product_id),'')::integer as product_id,
  nullif(trim(quantity),'')::integer as quantity,
  case 
  when order_date  ~'^\d{2}/\d{2}/\d{4}$' then 
  to_date(order_date,'DD/MM/YYYY')
  when order_date ~'^\d{4}/\d{2}/\d{2}$' then 
  to_date (order_date,'YYYY/MM/DD') 
  end as order_date, 
  lower(trim(status))::text as status ,
  case 
  when updated_at ~'^\d{2}/\d{2}/\d{4}$' then 
  to_date(updated_at,'DD/MM/YYYY')
  when updated_at ~'^\d{4}/\d{2}/\d{2}$' then 
  to_date (updated_at,'YYYY/MM/DD') 
  end as updated_at 
  from raw.orders 
  order by order_id asc
  ;
    """
alter_table:str="""
 ALTER TABLE staging.orders 
 add constraint orders_pk 
 primary key (order_id), 
 add constraint check_updated_at 
 check (updated_at>order_date);
    """


def staging_orders_init(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (drop_table,create_table,alter_table):
                cur.execute(stmt)




if __name__=="__main__":
    staging_orders_init()
