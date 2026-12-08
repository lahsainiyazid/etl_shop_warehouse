import psycopg 
from db_url import db_url 

drop_table:str="""
    DROP TABLE IF EXISTS staging.customers;
    """
create_table:str=r"""CREATE TABLE IF NOT EXISTS 
 staging.customers as select
 distinct on (customer_id)
 customer_id::integer as customer_id , 
 LOWER(full_name)::text as full_name,
 LOWER(email)::text as email,
 LOWER(city)::text as city ,
 case 
 when sign_up_date ~ '^\d{2}/\d{2}/\d{4}$' then 
 to_date(sign_up_date,'DD/MM/YYYY')
 when sign_up_date ~ '^\d{4}/\d{2}/\d{2}$' then 
 to_date (sign_up_date,'YYYY/MM/DD')
 END as sign_up_date, 
 case when updated_at ~ '^\d{2}/\d{2}/\d{4}$' then
 to_date (sign_up_date,'DD/MM/YYYY') 
 when updated_at  ~ '^\d{4}/\d{2}/\d{2}$' then 
 to_date (updated_at,'YYYY/MM/DD')
 END as updated_at
 from raw.customers
 order by customer_id desc;
"""
alter_table:str="""
 alter TABLE staging.customers 
 add constraint customers_pk 
 primary key (customer_id),
 add constraint check_update 
 check (updated_at>=sign_up_date);
    """
def create_staging_customers(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (drop_table,create_table,alter_table):
                cur.execute(stmt)


if __name__=="__main__":
    create_staging_customers()
