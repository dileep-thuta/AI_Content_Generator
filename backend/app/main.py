from fastapi import FastAPI

from app.routers.user import router as user_router
from app.routers.auth import router as auth_router

app = FastAPI(
    title="AI Content Generator API",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "API Running"
    }

from app.routers.content import router as content_router

app.include_router(content_router)