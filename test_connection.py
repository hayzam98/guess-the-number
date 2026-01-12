import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get DATABASE_URL
db_url = os.getenv("DATABASE_URL")

print("DATABASE_URL loaded:", db_url)

# Test connection
try:
    from sqlalchemy import create_engine
    engine = create_engine(db_url)
    with engine.connect() as conn:
        print("✅ Connection successful!")
except Exception as e:
    print(f"❌ Connection failed: {e}")

