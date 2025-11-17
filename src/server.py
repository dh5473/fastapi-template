from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.container import Container
from src.users.controller import router as users_router


def create_app() -> FastAPI:
    container = Container()

    app = FastAPI(
        title="FastAPI Template",
        version="0.1.0",
    )
    app.container = container

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Router 등록
    app.include_router(users_router)

    return app


app = create_app()


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "FastAPI Template",
        "version": "0.1.0",
        "message": "Server is running! 🚀",
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}
