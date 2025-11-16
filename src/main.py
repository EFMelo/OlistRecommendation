import sys
import uvicorn
from fastapi import FastAPI

from .api import router
from .cli import run_cli

app = FastAPI(
    title="Olist Recommendation API",
    description="API for product recommendations based on customer purchase history",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api/v1"
)


if __name__ == "__main__":
    if "--customer_id" in sys.argv:
        run_cli()
    else:
        uvicorn.run("src.main:app", host="0.0.0.0", port=8000, log_level="info", reload=True)