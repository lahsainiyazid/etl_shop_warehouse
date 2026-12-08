from dotenv import load_dotenv,find_dotenv 
import os 

_=load_dotenv(find_dotenv())
db_url=os.getenv("DB")


if __name__=="__main__":
    print("Our database url is:")
    print(db_url)
