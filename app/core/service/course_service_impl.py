from .course_service import CourseService

from ..domain.course import Course
from ..repository.course_repository import CourseRepository

class CourseServiceImpl(CourseService):

    def __init__(self, 
                 course_repository: CourseRepository):
        super().__init__()
        self.course_repository = course_repository
    
    def add_course(self, course: Course) -> Course:
        return self.course_repository.save(course)

    def find_by_id(self, id : int) -> Course: 
        return self.course_repository.find_by_id(id)

    def get_courses(self) -> list[Course]:
        return self.course_repository.find_all()


