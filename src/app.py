from fastapi import FastAPI
from src.controller.route_extraction import router
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI()

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8008)