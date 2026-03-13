"""
Test script for the Todo List application
"""
import asyncio
import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import get_db, test_connection, create_tables
from models import Task
from crud import TaskCRUD, TaskCreate, TaskUpdate
from sqlalchemy.orm import Session

async def test_database_operations():
    """
    Test basic database operations
    """
    print("🧪 Testing Todo List Application...")
    print("=" * 50)
    
    # Test database connection
    print("1. Testing database connection...")
    if not test_connection():
        print("❌ Database connection failed")
        return False
    print("✓ Database connection successful")
    
    # Create tables
    print("\n2. Creating database tables...")
    try:
        create_tables()
        print("✓ Tables created successfully")
    except Exception as e:
        print(f"❌ Failed to create tables: {e}")
        return False
    
    # Test CRUD operations
    print("\n3. Testing CRUD operations...")
    try:
        # Get database session
        db_gen = get_db()
        db = next(db_gen)
        
        # Create task
        task_data = TaskCreate(
            title="Test Task",
            description="This is a test task",
            completed=False
        )
        created_task = TaskCRUD.create_task(db, task_data)
        print(f"✓ Created task: {created_task.title}")
        
        # Get task
        retrieved_task = TaskCRUD.get_task(db, created_task.id)
        print(f"✓ Retrieved task: {retrieved_task.title}")
        
        # Update task
        update_data = TaskUpdate(
            title="Updated Test Task",
            completed=True
        )
        updated_task = TaskCRUD.update_task(db, created_task.id, update_data)
        print(f"✓ Updated task: {updated_task.title} (completed: {updated_task.completed})")
        
        # Get all tasks
        all_tasks = TaskCRUD.get_tasks(db)
        print(f"✓ Retrieved {len(all_tasks)} task(s)")
        
        # Get statistics
        stats = TaskCRUD.get_task_statistics(db)
        print(f"✓ Statistics: {stats}")
        
        # Delete task
        deleted = TaskCRUD.delete_task(db, created_task.id)
        print(f"✓ Deleted task: {deleted}")
        
        # Close session
        db.close()
        
    except Exception as e:
        print(f"❌ CRUD operations failed: {e}")
        return False
    
    print("\n🎉 All tests passed!")
    return True

def test_imports():
    """
    Test if all modules can be imported
    """
    print("\n4. Testing imports...")
    try:
        import main
        import database
        import models
        import crud
        import config
        print("✓ All modules imported successfully")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

async def main():
    """
    Main test function
    """
    print("🚀 Todo List Application Test Suite")
    print("=" * 50)
    
    # Check .env file
    if not os.path.exists(".env"):
        print("❌ .env file not found")
        return
    
    # Test database operations
    db_success = await test_database_operations()
    
    # Test imports
    import_success = test_imports()
    
    if db_success and import_success:
        print("\n🎉 All tests completed successfully!")
        print("\nYour application is ready to run!")
        print("Start with: python main.py")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    asyncio.run(main())
