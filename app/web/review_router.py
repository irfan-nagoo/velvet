from typing import Annotated
from fastapi import Depends, APIRouter

from ..core.service.review_service_impl import ReviewServiceImpl
from ..core.repository.in_memory_datastore import InMemoryDataStore
from ..core.domain.review import Review

review_router = APIRouter()
review_service = ReviewServiceImpl(InMemoryDataStore())


async def save(course_id: int, review: Review) -> Review:
    return review_service.add_review(course_id, review)
    
async def get_by_course_id(course_id: int) -> Review:
    return review_service.get_reviews_by_course_id(course_id)

@review_router.post("/courses/{course_id}")
async def add_review(review : Annotated[dict:, Depends(save)]):
    return review


@review_router.get("/courses/{course_id}")
async def get_reviews_by_course_id(reviews : Annotated[dict:, Depends(get_by_course_id)]):
    return reviews