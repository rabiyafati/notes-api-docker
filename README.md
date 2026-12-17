# Notes API with Docker and NGINX

![Tests](https://github.com/rabiyafati/notes-api-docker/actions/workflows/tests.yml/badge.svg)

A small API for saving notes. It runs in Docker, behind an NGINX reverse proxy, and you can try it in the browser with Swagger UI.

```
Browser or Postman  ->  NGINX (port 8080)  ->  Notes API (port 8000)
```

Only NGINX is open to the outside. The API stays inside the Docker network.

## Run it

You need Docker.

```bash
git clone https://github.com/rabiyafati/notes-api-docker.git
cd notes-api-docker
docker compose up --build
```

Open http://localhost:8080/docs to use Swagger UI. Press `Ctrl+C` to stop.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/health` | Checks that the app is running |
| GET | `/notes` | Shows all notes |
| POST | `/notes` | Saves a new note |
| GET | `/notes/{id}` | Shows one note |
| DELETE | `/notes/{id}` | Deletes one note |

## Run the tests

```bash
pip install -r requirements.txt pytest httpx
python -m pytest
```

## Built with

Python, FastAPI, Docker Compose and NGINX

## Limits and next steps

- Notes are kept in memory, so they disappear on restart. Next: save them in MongoDB.
- There is no login yet.
