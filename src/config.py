import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
# Load environment variables from .env file
load_dotenv()


# The connection string format is:
# 'postgresql://user:password@host:port/database_name'
engine = create_engine(os.getenv("DATABASE_URL"))
