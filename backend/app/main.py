from fastapi import FastAPI
from .routes import users, posts, interactions

app = FastAPI()

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(interactions.router)

@app.get("/")
def read_root():
    return {"message": "Hello, Instagram Clone!"}
