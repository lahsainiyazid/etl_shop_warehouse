import os 
from dotenv import load_dotenv,find_dotenv 



_=load_dotenv(find_dotenv())

db_url=os.getenv("DB")


if __name__=="__main__":
    print(db_url)
