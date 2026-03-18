# UST-pythonweb-hw-06

## Run PostgreSQL in Docker

```bash
docker run --name hw6 -p 5432:5432 -e POSTGRES_PASSWORD=1 -d postgres
```

## Install dependencies
```bash
pip install -r requirements.txt
```

## Environment
Create `.env`
```bash
DB_URL=postgresql+psycopg2://postgres:1@localhost:5432/postgres
```

## Run migrations
```bash
alembic revision --autogenerate -m "Init models"
alembic upgrade head
```

## Seed database
```bash
python seed.py
```

## CLI examples

CLI examples

```bash
python main.py -a create -m Teacher -n "Boris Johnson"
```

List teachers:

```bash
python main.py -a list -m Teacher
```
