from src.database import init_db, engine
from sqlalchemy import text

def test_connection():
    """Test database connection"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ Database connection successful!")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing database connection...")
    if test_connection():
        print("\nCreating tables...")
        init_db()
        print("\n🎉 Database setup complete!")
    else:
        print("\n❌ Please check your database configuration")

