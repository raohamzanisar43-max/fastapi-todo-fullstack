#!/usr/bin/env python3
"""
Check the tasks table structure and data
"""
import psycopg
from config import settings
import re

def check_tasks_table():
    try:
        # Convert SQLAlchemy URL to psycopg connection string
        db_url = settings.DATABASE_URL
        # Extract connection info from postgresql+psycopg://user:pass@host:port/db
        match = re.match(r'postgresql\+psycopg://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)', db_url)
        if match:
            user, password, host, port, database = match.groups()
            conn_string = f"host={host} port={port} dbname={database} user={user} password={password}"
        else:
            raise ValueError("Invalid database URL format")
        
        conn = psycopg.connect(conn_string)
        cursor = conn.cursor()
        
        # Check table structure
        cursor.execute("""
            SELECT column_name, data_type, is_nullable, column_default 
            FROM information_schema.columns 
            WHERE table_name = 'tasks' 
            ORDER BY ordinal_position
        """)
        
        columns = cursor.fetchall()
        print('Tasks table structure:')
        for col in columns:
            print(f'  {col[0]}: {col[1]} (nullable: {col[2]}, default: {col[3]})')
        
        # Check if table has data
        cursor.execute('SELECT COUNT(*) FROM tasks')
        count = cursor.fetchone()[0]
        print(f'\nCurrent tasks in database: {count}')
        
        # Show sample data
        if count > 0:
            cursor.execute('SELECT id, title, completed, created_at FROM tasks LIMIT 3')
            tasks = cursor.fetchall()
            print('\nSample tasks:')
            for task in tasks:
                print(f'  ID: {task[0]}, Title: {task[1]}, Completed: {task[2]}, Created: {task[3]}')
        
        conn.close()
        print('\nDatabase connection successful!')
        return True
        
    except Exception as e:
        print(f'Error: {e}')
        return False

if __name__ == "__main__":
    check_tasks_table()
