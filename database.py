from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url="postgresql://postgres:madhu0423@localhost:5432/telusko"
engine=create_engine(db_url)
sess=sessionmaker(autocommit=False, autoflush=False, bind=engine)