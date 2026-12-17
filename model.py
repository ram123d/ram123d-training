from sqlalchemy import Column,INTEGER,String
from  database import Base
class student(Base):
 __tablename__="studentmarks"
 id=Column(INTEGER,primary_key=True, index=True)
 name=Column(String(100),nullable=False)
 coursename=Column(String(100),nullable=False)
 html=Column(INTEGER)
 css=Column(INTEGER)
 javascript=Column(INTEGER)
 python=Column(INTEGER)
 react=Column(INTEGER)
 total=Column(INTEGER,nullable=False)
 avg=Column(INTEGER,nullable=False)
 grade=Column(String(20),nullable=False)
 result=Column(String(10),nullable=False)
