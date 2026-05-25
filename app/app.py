from fastapi import FastAPI
from app.router.health_router import router as health_router
from app.router.tts_router import router as tts_router
class Runnable:

    def __init__(self):
        self.app = FastAPI()
        self.app.include_router(health_router)
        self.app.include_router(tts_router)

    def create_app(self) -> FastAPI:
        return self.app
