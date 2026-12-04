import psycopg 
from db_url import db_url 

def create_schemas(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            CREATE SCHEMA IF NOT EXISTS raw;
                        """)
            cur.execute("""
            CREATE SCHEMA IF NOT EXISTS staging;
                        """)
            cur.execute("""
            CREATE SCHEMA IF NOT EXISTS marts;
                        """)
    print("Schemas successfuly created!")    


if __name__=="__main__":
    create_schemas()
