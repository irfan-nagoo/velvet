from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.schedule.review_summary_job import apscheduler
from app.web.course_router import course_router
from app.web.review_router import review_router

@asynccontextmanager
async def start_hook(app: FastAPI):
    apscheduler.start()

    yield

    apscheduler.shutdown()

app = FastAPI(lifespan=start_hook)
app.include_router(router=course_router,
                   prefix="/courses",
                   tags=["Course Router"])

app.include_router(router=review_router,
                   prefix="/reviews",
                   tags=["Review Router"])
    




