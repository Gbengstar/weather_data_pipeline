from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, Date, String
from config import engine

Base = declarative_base()


class Weather(Base):
    __tablename__ = 'weathers'

    id = Column(Integer, primary_key=True)
    temp = Column(Integer)
    min_temp = Column(Integer)
    max_temp = Column(Integer)
    pressure = Column(Integer)
    humidity = Column(Integer)
    wind_speed = Column(Integer)
    sea_level = Column(Integer)
    ground_level = Column(Integer)
    feels_like = Column(Integer)
    description = Column(String)
    date = Column(Date)

    def __repr__(self):
        return f"<Weather(description='{self.description}')>"


# This command creates the table in the database if it doesn't exist
Base.metadata.create_all(engine)
