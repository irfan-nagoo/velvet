from abc import ABC, abstractmethod

from ..domain.course import Course

class CourseService(ABC):


    @abstractmethod
    def add_course(self, course: Course) -> Course:
        ...

    @abstractmethod
    def find_by_id(self, id : int) -> Course:
        ...

    @abstractmethod
    def get_courses(self) -> list[Course]:
        ...


