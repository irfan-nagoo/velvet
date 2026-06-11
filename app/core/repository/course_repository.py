from abc import ABC, abstractmethod
from ..domain.course import Course


class CourseRepository(ABC):

    @abstractmethod
    def save(self, course: Course) -> Course:
        ...

    @abstractmethod
    def find_by_id(self, id : int) -> Course:
        ...    

    @abstractmethod
    def find_all(self) -> list[Course]:
        ...