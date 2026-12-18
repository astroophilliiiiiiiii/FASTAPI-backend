from dotenv import load_dotenv 
import os 
from sqlalchemy import create_engine , MetaData # for schema defintions , or properties wanna attach to the table
from sqlalchemy.orm import sessionmaker 
from sqlalchemy.orm import declarative_base  # for making a base class from which all other models inherit
# all entities that will become the table -- require this base class from which they'll inherit 

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL) # factory for connection objects , contains a connection pool 
# that minimises the cost of connecting to db by reusing existing connections and providas a consistent API for working with transactions  

metadata = MetaData()
SessionLocal = sessionmaker( autocommit=False , autoflush =False , bind = engine )
# autocommit for transaction management 
Base = declarative_base()



