from sqlalchemy import Column, Integer, String
from database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    city = Column(String, index=True)
    transaction_type = Column(String, index=True)  # rent or buy
    property_type = Column(String, index=True) # flat or house
    price = Column(Integer, index=True)
    image_url = Column(String)
