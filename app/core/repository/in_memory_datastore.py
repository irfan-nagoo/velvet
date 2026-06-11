from .course_repository import CourseRepository
from .review_repository import ReviewRepository
from ..domain.course import Course
from ..domain.review import Review

class InMemoryDataStore(CourseRepository, ReviewRepository):

    data_store = {}

    def save(self, course: Course) -> Course:
        InMemoryDataStore.data_store[course.id] = course
        return course

    def find_all(self) -> list[Course]:
        return InMemoryDataStore.data_store.values()
    
    def find_by_id(self, id : int) -> Course:
        return InMemoryDataStore.data_store.get(id)


    def saveReview(self, course_id :int, review: Review) -> Review:
        
        course: Course = InMemoryDataStore.data_store.get(course_id)
        if  course is not None:
            course.reviews.append(review)
            return review
        
        return None

    def find_by_course_id(self, course_id :int) -> list[Review]:    

        course: Course = InMemoryDataStore.data_store.get(course_id)
        if  course is not None:
            return course.reviews
        
        return None