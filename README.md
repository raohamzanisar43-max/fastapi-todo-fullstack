# Professional Todo List Application

A full-stack Todo List application with a FastAPI backend and PostgreSQL database, featuring a modern responsive frontend.

## Features

### Backend (FastAPI + PostgreSQL)
- **RESTful API** with full CRUD operations
- **PostgreSQL database** with SQLAlchemy ORM
- **Database migrations** using Alembic
- **Environment configuration** with .env support
- **Professional error handling** and logging
- **CORS support** for frontend integration
- **API documentation** with Swagger/OpenAPI
- **Task statistics** endpoint
- **Bulk operations** (clear completed tasks)

### Frontend (HTML/CSS/JavaScript)
- **Modern responsive design** with TailwindCSS
- **Real-time task management**
- **Task filtering** (All, Pending, Completed)
- **Task statistics** dashboard
- **Modal editing** interface
- **Toast notifications** for user feedback
- **Loading states** and error handling
- **Professional animations** and transitions

## Project Structure

```
To_Do_List/
├── main.py              # FastAPI application
├── database.py          # Database configuration
├── models.py            # SQLAlchemy models
├── crud.py              # CRUD operations
├── config.py            # Application settings
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (create from .env.example)
├── .env.example         # Environment variables template
├── alembic.ini          # Alembic configuration
├── alembic/             # Database migrations
│   ├── env.py          # Alembic environment
│   └── versions/       # Migration files
├── index.html          # Frontend HTML
├── script.js           # Frontend JavaScript
├── styles.css          # Frontend CSS
└── README.md           # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- Node.js (optional, for frontend development)

### 1. Clone and Setup
```bash
git clone <repository-url>
cd To_Do_List
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup PostgreSQL Database
```sql
-- Create database
CREATE DATABASE todo_list_db;

-- Create user (optional, recommended for production)
CREATE USER todo_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE todo_list_db TO todo_user;
```

### 5. Configure Environment
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your database credentials
DATABASE_URL=postgresql://todo_user:your_password@localhost:5432/todo_list_db
```

### 6. Run Database Migrations
```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Create tasks table"

# Apply migrations
alembic upgrade head
```

### 7. Start the Application
```bash
# Development mode
python main.py

# Or using uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 8. Access the Application
- **Frontend**: http://localhost:8000 (or open index.html directly)
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## API Endpoints

### Tasks
- `GET /tasks` - Get all tasks (with optional filtering)
- `GET /tasks/{task_id}` - Get a specific task
- `POST /tasks` - Create a new task
- `PUT /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task

### Statistics & Bulk Operations
- `GET /tasks/statistics` - Get task statistics
- `DELETE /tasks/completed` - Delete all completed tasks

### System
- `GET /` - API information and endpoints

## Frontend Features

### Task Management
- **Create Tasks**: Add new tasks with title and optional description
- **Edit Tasks**: Modify task details through a modal interface
- **Delete Tasks**: Remove tasks with confirmation
- **Toggle Completion**: Mark tasks as complete/incomplete

### Filtering & Organization
- **Status Filter**: Filter tasks by All, Pending, or Completed
- **Real-time Statistics**: Live count of total, completed, and pending tasks
- **Bulk Operations**: Clear all completed tasks at once

### User Experience
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Toast Notifications**: Non-intrusive feedback for user actions
- **Loading States**: Visual feedback during API operations
- **Error Handling**: Graceful error messages and recovery
- **Smooth Animations**: Professional transitions and micro-interactions

## Development

### Adding New Features
1. **Backend**: Add new endpoints in `main.py`
2. **Database**: Create models in `models.py` and CRUD operations in `crud.py`
3. **Migrations**: Use Alembic to manage database schema changes
4. **Frontend**: Update `script.js` and `styles.css` as needed

### Database Migrations
```bash
# Create new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

### Environment Variables
See `.env.example` for all available configuration options:

- `DATABASE_URL`: PostgreSQL connection string
- `DEBUG`: Enable debug mode (True/False)
- `SECRET_KEY`: FastAPI secret key
- `ALLOWED_ORIGINS`: CORS allowed origins
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)

## Production Deployment

### Security Considerations
1. **Environment Variables**: Never commit `.env` to version control
2. **Database Security**: Use strong passwords and limit database user permissions
3. **CORS**: Configure `ALLOWED_ORIGINS` to specific domains
4. **Secret Key**: Use a strong, random `SECRET_KEY`

### Docker Deployment (Optional)
```dockerfile
# Dockerfile example
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the API documentation at `/docs`
2. Review the console logs for error messages
3. Ensure PostgreSQL is running and accessible
4. Verify environment variables are correctly set
