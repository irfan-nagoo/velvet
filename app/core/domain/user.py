from pydantic.dataclasses import dataclass
#from ..domain.course import Course
#from ..domain.review import Review

@dataclass
class User:

    id: int
    name: str
    #courses_presented: list[Course]
    #courses_attended: list[Course]
    #reviews : list[Review]