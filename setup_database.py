"""
Database setup script for Todo List application
"""
import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

def setup_database():
    """
    Set up the database and create tables
    """
    # Load environment variables
    load_dotenv()
    
    # Get database URL
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("Error: DATABASE_URL not found in environment variables")
        return False
    
    print(f"Connecting to database: {database_url.split('@')[1]}")  # Hide password
    
    try:
        # Create engine
        engine = create_engine(database_url)
        
        # Test connection
        with engine.connect() as connection:
            print("✓ Database connection successful!")
            
            # Create database if it doesn't exist (for PostgreSQL)
            try:
                # Check if we can connect to the specific database
                connection.execute(text("SELECT 1"))
                print("✓ Database 'todo_list_db' exists and is accessible")
            except Exception as e:
                if "does not exist" in str(e):
                    print("⚠ Database 'todo_list_db' does not exist. Please create it manually:")
                    print("   CREATE DATABASE todo_list_db;")
                    return False
                else:
                    raise e
        
        # Import and create tables
        from models import Base
        Base.metadata.create_all(bind=engine)
        print("✓ Database tables created successfully!")
        
        return True
        
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False

def main():
    """
    Main setup function
    """
    print("🚀 Setting up Todo List Database...")
    print("=" * 50)
    
    # Check if .env file exists
    if not os.path.exists(".env"):
        print("❌ .env file not found. Please create it from .env.example")
        print("   and update your database credentials.")
        return
    
    # Check if password is still the placeholder
    with open(".env", "r") as f:
        env_content = f.read()
        if "your_password" in env_content:
            print("❌ Please update your database password in .env file")
            print("   Replace 'your_password' with your actual PostgreSQL password")
            return
    
    # Setup database
    if setup_database():
        print("\n🎉 Database setup completed successfully!")
        print("\nNext steps:")
        print("1. Run the application: python main.py")
        print("2. Open your browser to: http://localhost:8000")
        print("3. Or view API docs: http://localhost:8000/docs")
    else:
        print("\n❌ Database setup failed. Please check the error messages above.")
        print("\nTroubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Verify your database credentials in .env")
        print("3. Create the database: CREATE DATABASE todo_list_db;")

if __name__ == "__main__":
    main()
