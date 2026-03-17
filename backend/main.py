from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings 

from app.routes.auth import routes_auth
from app.routes.projects import routes_project

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_auth)
app.include_router(routes_project)
