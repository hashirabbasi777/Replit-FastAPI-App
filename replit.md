# FastAPI Todo Application

## Overview
A FastAPI application providing a RESTful API for todo list management with CRUD operations. Built on November 22, 2025.

## Features
- **Hello World Endpoint**: GET / returns a simple greeting
- **Create Todo**: POST /todos - Create new todo items
- **Read All Todos**: GET /todos - List all todo items
- **Read Single Todo**: GET /todos/{todo_id} - Get a specific todo by ID
- **Update Todo**: PUT /todos/{todo_id} - Update an existing todo
- **Delete Todo**: DELETE /todos/{todo_id} - Delete a todo item
- **Auto Documentation**: Swagger UI at /docs, ReDoc at /redoc

## Tech Stack
- **Framework**: FastAPI 0.104.1
- **Server**: Uvicorn with standard extras
- **Validation**: Pydantic 2.5.0
- **Storage**: In-memory dictionary (not persistent)
- **Python Version**: 3.11

## Project Structure
```
.
├── main.py              # Main FastAPI application with all endpoints
├── requirements.txt     # Python dependencies
└── replit.md           # This file
```

## API Endpoints

### Hello World
- **GET /** - Returns a welcome message

### Todo CRUD Operations
- **POST /todos** - Create a new todo
  - Request body: `{"title": "string", "description": "string"}`
  - Returns: Todo object with generated ID
  
- **GET /todos** - Get all todos
  - Returns: List of all todo items
  
- **GET /todos/{todo_id}** - Get a specific todo
  - Returns: Single todo object or 404 if not found
  
- **PUT /todos/{todo_id}** - Update a todo
  - Request body: `{"title": "string", "description": "string"}` (both optional, but at least one required)
  - Returns: Updated todo object, 404 if not found, or 400 if no fields provided
  
- **DELETE /todos/{todo_id}** - Delete a todo
  - Returns: 204 No Content on success, 404 if not found

## Data Models
- **TodoCreate**: title (required), description (optional)
- **TodoUpdate**: title (optional), description (optional)
- **Todo**: id (UUID), title, description

## Running the Application
The application runs on port 5000 and is accessible via the Replit webview.

## Recent Changes
- **2025-11-22**: Initial project setup with FastAPI hello world and complete CRUD operations for todos

## Architecture
- RESTful API design with proper HTTP status codes
- In-memory storage using Python dictionary
- UUID-based todo identification
- Pydantic models for request/response validation
- Automatic OpenAPI documentation generation
