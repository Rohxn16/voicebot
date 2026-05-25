import uvicorn
from fastapi import FastAPI
from app.app import Runnable

runnable = Runnable()
app = runnable.create_app()

def run(app:FastAPI):
    uvicorn.run(
            app=app,
            host='0.0.0.0',
            port=8000,
            reload=False
            )

if __name__ == '__main__':
    run(app=app)
