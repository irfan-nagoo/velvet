from typing import Annotated
from fastapi import Depends, APIRouter

from ..core.service.course_service_impl import CourseServiceImpl
from ..core.repository.in_memory_datastore import InMemoryDataStore
from ..core.domain.course import Course

course_router = APIRouter()
course_service = CourseServiceImpl(InMemoryDataStore())


async def save(course: Course) -> Course:
    return course_service.add_course(course)
    
async def get_by_id(id: int) -> Course:
    return course_service.find_by_id(id)

@course_router.post("/")
async def add_course(course : Annotated[dict:, Depends(save)]):
    return course


@course_router.get("/")
async def get_by_id(course : Annotated[dict:, Depends(get_by_id)]):
    return course