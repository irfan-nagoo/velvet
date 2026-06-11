from abc import ABC, abstractmethod

from ..domain.review import Review


class ReviewService(ABC):

    @abstractmethod
    def add_review(self, course_id: int, review: Review) -> Review:
        ...

    @abstractmethod
    def get_reviews_by_course_id(self, course_id: int) -> list[Review]:
        ...
