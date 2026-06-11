from typing import Optional
from pydantic.dataclasses import dataclass
from dataclasses import field
from .user import User
from .review import Review

@dataclass
class Course:

    id: int
    title: str
    duration: float
    presenter: User
    reviews: Optional[list[Review]] = field(default_factory=list)
    
    