from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from .api import auth, transactions, graph, alerts, explain, audit, admin
from .core.logging import configure_logging


def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(
        title="R̥ṇaTantra Financial Intelligence API",
        version="0.1.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )
    
    @app.get("/")
    def home ():
        return {"message": "Hruntantra API is running"}

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def add_request_id(request: Request, call_next):
        response = await call_next(request)
        return response

    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(transactions.router, prefix="/api/transactions", tags=["transactions"])
    app.include_router(graph.router, prefix="/api/graph", tags=["graph"])
    app.include_router(alerts.router, prefix="/api/alerts", tags=["alerts"])
    app.include_router(explain.router, prefix="/api/explain", tags=["explain"])
    app.include_router(audit.router, prefix="/api/audit", tags=["audit"])
    app.include_router(admin.router, prefix="/api/admin", tags=["admin"])

    return app


app = create_app()

