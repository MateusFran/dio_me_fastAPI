from fastapi import FastAPI, status
from datetime import datetime, UTC
from pydantic import BaseModel

app = FastAPI()

fake_db = [
    {
        "title": "Criando uma aplicação com Django",
        "date": datetime.now(UTC),
        "published": True,
    },
    {
        "title": "Criando uma aplicação com FastAPI",
        "date": datetime.now(UTC),
        "published": True,
    },
    {
        "title": "Criando uma aplicação com Flask",
        "date": datetime.now(UTC),
        "published": True,
    },
    {
        "title": "Criando uma aplicação com Starlett",
        "date": datetime.now(UTC),
        "published": False,
    },
]


class Post(BaseModel):
    title: str
    date: datetime = datetime.now(UTC)
    published: bool = False


# Utilizando um método POST para criar posts
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    fake_db.append(post.model_dump())
    return post


# Query parameter
@app.get("/posts")
def read_posts(limit: int, skip: int = 0, published: bool = True):
    return [
        post for post in fake_db[skip : skip + limit] if post["published"] is published
    ]


# Path parameter
@app.get("/posts/{framework}")
def read_framework_posts(framework: str):
    return {
        "posts": [
            {
                "title": f"Internacionalizando uma app {framework}",
                "date": datetime.now(UTC),
            },
            {
                "title": f"Criando uma aplicação com {framework}",
                "date": datetime.now(UTC),
            },
        ]
    }
