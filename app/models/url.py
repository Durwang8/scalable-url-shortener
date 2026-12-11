from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.sql import func
from app.database.Base import Base
from datetime import datetime,timezone

class URL(Base):
    __tablename__="urls"


    id=Column(Integer,primary_key=True,index=True)
    original_url=Column(String,nullable=False)
    short_code=Column(String(20),unique=True,nullable=False,index=True)
    created_at=Column(DateTime(timezone=True),
                      server_default=func.now(),
                      nullable=False)
    
    expire_at=Column(DateTime(timezone=True),nullable=True)

