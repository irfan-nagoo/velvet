from abc import ABC, abstractmethod
from ..domain.review import Review


class ReviewRepository(ABC):


    @abstractmethod
    def saveReview(self, course_id :int, review: Review) -> Review:
        ...

    @abstractmethod
    def find_by_course_id(self, course_id :int) -> list[Review]:
        ...