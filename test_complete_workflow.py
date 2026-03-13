#!/usr/bin/env python3
"""
Complete workflow test for the Todo List application
"""
import requests
import json
import time

API_BASE_URL = "http://localhost:8000"

def test_api():
    """Test the complete API workflow"""
    print("Testing Todo List API Workflow...")
    
    # Test health check
    print("\n1. Testing health check...")
    response = requests.get(f"{API_BASE_URL}/health")
    print(f"   Health check: {response.status_code} - {response.json()}")
    
    # Test get tasks (should be empty initially)
    print("\n2. Getting initial tasks...")
    response = requests.get(f"{API_BASE_URL}/tasks")
    initial_tasks = response.json()
    print(f"   Initial tasks: {len(initial_tasks)} tasks")
    
    # Test create task
    print("\n3. Creating a new task...")
    task_data = {
        "title": "Complete Workflow Test Task",
        "description": "This task was created during automated testing"
    }
    response = requests.post(f"{API_BASE_URL}/tasks", json=task_data)
    created_task = response.json()
    print(f"   Created task: {created_task['title']} (ID: {created_task['id']})")
    
    # Test get tasks again
    print("\n4. Getting tasks after creation...")
    response = requests.get(f"{API_BASE_URL}/tasks")
    tasks_after_create = response.json()
    print(f"   Tasks after creation: {len(tasks_after_create)} tasks")
    
    # Test statistics
    print("\n5. Getting task statistics...")
    response = requests.get(f"{API_BASE_URL}/tasks/statistics")
    stats = response.json()
    print(f"   Statistics: {stats}")
    
    # Test update task
    print("\n6. Updating task status...")
    task_id = created_task['id']
    update_data = {"completed": True}
    response = requests.put(f"{API_BASE_URL}/tasks/{task_id}", json=update_data)
    updated_task = response.json()
    print(f"   Updated task completed status: {updated_task['completed']}")
    
    # Test statistics after update
    print("\n7. Getting statistics after update...")
    response = requests.get(f"{API_BASE_URL}/tasks/statistics")
    updated_stats = response.json()
    print(f"   Updated statistics: {updated_stats}")
    
    # Test delete task
    print("\n8. Deleting task...")
    response = requests.delete(f"{API_BASE_URL}/tasks/{task_id}")
    print(f"   Delete response status: {response.status_code}")
    
    # Final statistics
    print("\n9. Final statistics...")
    response = requests.get(f"{API_BASE_URL}/tasks/statistics")
    final_stats = response.json()
    print(f"   Final statistics: {final_stats}")
    
    print("\nAPI workflow test completed successfully!")
    return True

if __name__ == "__main__":
    try:
        test_api()
    except Exception as e:
        print(f"Test failed: {e}")
