# TODO App

A simple and lightweight REST API for managing todo items, built with **FastAPI**.

## 📋 Description

This TODO App provides a RESTful API that allows users to:

- **Create** new todo items
- **Read** all existing todos
- **Delete** specific todo items by index

The application is built using FastAPI, a modern, fast (high-performance) Python web framework for building APIs.

## 🚀 Features

- Fast and efficient REST API endpoints
- Simple in-memory todo storage
- Easy to use and extend
- Automatic API documentation (Swagger UI)

## 🛠️ Tech Stack

- **Python** >= 3.12
- **FastAPI** >= 0.128.0

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd todo-app
   ```

2. **Install dependencies**

   ```bash
   pip install fastapi[standard]
   ```

   Or using the pyproject.toml:

   ```bash
   pip install .
   ```

## ▶️ Running the Application

Start the FastAPI server using uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## 📚 API Endpoints

| Method   | Endpoint     | Description                 |
| -------- | ------------ | --------------------------- |
| `POST`   | `/todos`     | Create a new todo item      |
| `GET`    | `/todos`     | Get all todo items          |
| `DELETE` | `/todos/{i}` | Delete a todo item by index |

### API Examples

#### Create a Todo

```bash
curl -X POST "http://127.0.0.1:8000/todos?todo=Buy%20groceries"
```

#### Get All Todos

```bash
curl -X GET "http://127.0.0.1:8000/todos"
```

#### Delete a Todo

```bash
curl -X DELETE "http://127.0.0.1:8000/todos/0"
```

## 📖 API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## 📁 Project Structure

```
todo-app/
├── app/
│   └── main.py        # FastAPI application and routes
├── main.py            # Entry point script
├── pyproject.toml     # Project configuration and dependencies
└── README.md          # Project documentation
```

## 📝 License

This project is open source and available for personal and educational use.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
