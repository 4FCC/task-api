# Task API – FastAPI + PostgreSQL + Docker

REST API for task management built with FastAPI, PostgreSQL and Docker.

## Features
- Create tasks
- List tasks
- Mark task as completed
- Delete tasks
- PostgreSQL persistence
- Dockerized database

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker

## Run locally

```bash
docker compose up -d
uvicorn app.main:app --reload