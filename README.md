# FastAPI Books API

A small REST API built while learning FastAPI. It creates, reads, updates and deletes books, with request validation by Pydantic.

## Run

```bash
pip install -r requirements.txt
uvicorn crud:app --reload
```

Then open http://127.0.0.1:8000/docs to try every endpoint in the browser.

## Endpoints (`crud.py`)

| Method | Path | Action |
|---|---|---|
| GET | `/book` | List all books |
| GET | `/book/{book_id}` | Get one book |
| POST | `/book` | Add a book |
| PUT | `/book/{book_id}` | Update a book |
| DELETE | `/book/{book_id}` | Delete a book |

`main.py` holds earlier practice with path parameters, query parameters and request bodies.

Books are kept in memory, so they reset when the server restarts. A database would be the next step.

## Author

Sujan Aryal · [GitHub](https://github.com/sujan7787)
