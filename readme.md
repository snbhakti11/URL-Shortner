# URL Shortener API

A simple URL shortener API built with FastAPI and PostgreSQL.

## Features
- Shorten long URLs
- Redirect to original URLs
- Unique short codes
- PostgreSQL database for persistence

## Prerequisites
- Python 3.8+
- PostgreSQL
- pip (Python package manager)

## Setup

1. Clone the repository
2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up PostgreSQL:
```bash
brew services start postgresql
createdb urlshortener
```

5. Create a `.env` file in the root directory with your database configuration:
```
DATABASE_URL=postgresql://bhaktisn@localhost:5432/urlshortener
```

## Running the Application

1. Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```

2. The API will be available at `http://localhost:8000`

## API Endpoints

### POST /shorten
Shorten a URL

Request body:
```json
{
    "long_url": "https://example.com"
}
```

Response:
```json
{
    "long_url": "https://example.com",
    "short_code": "abc123",
    "short_url": "http://localhost:8000/abc123"
}
```

### GET /{short_code}
Redirect to the original URL

## Testing with Postman

1. **POST /shorten**:
   - URL: `http://localhost:8000/shorten`
   - Method: POST
   - Headers: `Content-Type: application/json`
   - Body: `{ "long_url": "https://example.com" }`

2. **GET /{short_code}**:
   - URL: `http://localhost:8000/{short_code}`
   - Method: GET
   - Replace `{short_code}` with the actual short code from the POST response.

## Checking the Database in Terminal

1. Connect to the database:
```bash
psql -d urlshortener
```

2. List all tables:
```sql
\dt
```

3. View all entries in the `urls` table:
```sql
SELECT * FROM urls;
```

4. Exit `psql`:
```sql
\q
```

## API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
