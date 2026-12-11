from sqlalchemy import text
from app.database.connection import engine

try:
    with engine.connect() as connection:
        result= connection.execute(text("Select 1"))
        print("DataBase connection susscesfully")
        print("Result:",result.scalar())

except Exception as e:
    print("Databse failed")
    print(e) 