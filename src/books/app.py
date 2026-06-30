from fastapi import FastAPI
from books.routes.health import health

def create_app():
    app = FastAPI()
    app.add_api_route(path="/health",endpoint=health, methods=["GET"])
    return app