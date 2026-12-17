
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

# Load environment variables from the root .env file
load_dotenv()

# Read database URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not configured")

# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)
