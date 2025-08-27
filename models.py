from sqlalchemy import Column, String, UUID as SQLUUID

from database import Base


class Task(Base):
    __tablename__ = "tasks"
    id = Column(SQLUUID(as_uuid=True), primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    status = Column(String)