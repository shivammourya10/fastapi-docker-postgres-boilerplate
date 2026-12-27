# FastAPI Products API

A simple REST API for managing products using FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- List all products
- Get a product by ID
- Create, update, and delete products
- PostgreSQL persistence through SQLAlchemy

## Requirements

- Python 3.9 or newer
- Docker and Docker Compose
- Python packages: `fastapi`, `uvicorn`, `sqlalchemy`, and `psycopg2`

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Install the required packages:

   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary
   ```

3. Start PostgreSQL with Docker Compose:

   ```bash
   docker compose up -d
   ```

4. Start the API:

   ```bash
   uvicorn main:app --reload
   ```

The API is available at `http://127.0.0.1:8000`.
Interactive API documentation is available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Database Configuration

Docker Compose creates a PostgreSQL database with:

- Host: `localhost`
- Port: `5432`
- Database: `mydatabase`
- User: `myuser`
- Password: `mypassword`

Database tables are created automatically when `main.py` starts.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | API health/message endpoint |
| `GET` | `/products` | List all products |
| `GET` | `/product/{id}` | Get a product by ID |
| `POST` | `/product` | Create a product |
| `PUT` | `/product?id={id}` | Update a product |
| `DELETE` | `/product?id={id}` | Delete a product |

## Example Product Request

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "Gaming laptop",
  "price": 1499.0,
  "quantity": 10
}
```

Send this JSON body to `POST /product`.

## Stop the Database

```bash
docker compose down
```

To remove the database data volume as well:

```bash
docker compose down -v
```
