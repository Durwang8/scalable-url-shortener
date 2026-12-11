# Scalable URL Shortener

A URL shortener application built using **Python, FastAPI, PostgreSQL, and Redis**. It converts long URLs into short, shareable links using Base62 encoding, supports configurable link expiration, and uses Redis for caching frequently accessed URLs.

## Features

- **URL Shortening:** Converts long URLs into compact short links.
- **Base62 Encoding:** Generates short codes using database record IDs.
- **URL Redirection:** Redirects users to their original destination.
- **Link Expiration:** Supports configurable expiration periods, including custom date and time.
- **Redis Caching:** Caches URL mappings to reduce repeated database lookups.
- **PostgreSQL Integration:** Stores original URLs, short codes, and expiration timestamps.
- **Web Interface:** Simple interface for creating and copying short URLs.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| PostgreSQL | Persistent data storage |
| SQLAlchemy | Database ORM |
| Redis | URL caching |
| HTML, CSS, JavaScript | Frontend |
| Uvicorn | ASGI server |

## Architecture

The application follows this general flow:

1. User enters a long URL through the web interface.
2. Frontend sends a POST request to the FastAPI backend.
3. Backend generates a unique short code using Base62 encoding.
4. Original URL and short code are stored in PostgreSQL.
5. When a short URL is accessed, the application checks Redis for a cached mapping.
6. If the mapping is not cached, the application retrieves it from PostgreSQL.
7. The application checks expiration and redirects the user to the original URL.

## Project Structure

```text
scalable-url-shortener/
│
├── app/
│   ├── database/
│   │   ├── Base.py
│   │   ├── connection.py
│   │   ├── session.py
│   │   └── redis.py
│   │
│   ├── models/
│   │   └── url.py
│   │
│   ├── routes/
│   │
│   ├── services/
│   │   └── Base62.py
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── main.py
│
├── tests/
│   └── benchmark.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Durwang8/scalable-url-shortener.git
cd scalable-url-shortener
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure your PostgreSQL database connection.

Do not commit your `.env` file or expose database credentials.

### 5. Start PostgreSQL and Redis

Ensure PostgreSQL is running and the Redis server is available.

### 6. Initialize the database

```bash
python -m app.database.init__db
```

### 7. Run the application

```bash
python -m uvicorn app.main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/url` | Creates a shortened URL |
| GET | `/{short_code}` | Redirects to the original URL |

### Example: Create a short URL

**Request**

```json
{
  "url": "https://www.example.com",
  "expire_at": null
}
```

**Response**

```json
{
  "original_url": "https://www.example.com/",
  "short_code": "a",
  "expire_at": null
}
```

## Performance Benchmarking

A benchmark script is included to compare PostgreSQL lookups with Redis lookups in the local development environment.

Run it using:

```bash
python -m tests.benchmark
```

Results may vary depending on hardware, database configuration, and network overhead.

## Future Improvements

- Automated API testing using Pytest.
- Improved analytics and URL access tracking.
- Rate limiting and abuse prevention.
- Better monitoring and performance optimization.
- Deployment and production configuration.

## Author

**Durwang Chavan**

GitHub: [Durwang8](https://github.com/Durwang8)