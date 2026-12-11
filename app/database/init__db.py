from app.database.connection import engine
from app.database.Base import Base
from app.models.url import URL

Base.metadata.create_all(bind=engine)

print("database table created")

