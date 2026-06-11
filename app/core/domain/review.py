from pydantic.dataclasses import dataclass
from datetime import datetime
from .user import User
#from .course import Course
from ..constant.review_type import ReviewType

@dataclass
class Review:

    id: int
    text: str
    type: ReviewType
    author: User
    #course: Course
    timestamp: datetime
