from fastapi import FastAPI

from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="Assistant IT intelligent basé sur le RAG."
)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}