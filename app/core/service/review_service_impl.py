from ..domain.review import Review
from .review_service import ReviewService
from ..repository.review_repository import ReviewRepository

class ReviewServiceImpl(ReviewService):

    def __init__(self, 
                 review_repository: ReviewRepository):
        super().__init__()
        self.review_repository = review_repository

    def add_review(self, course_id: int, review: Review) -> Review:
        return self.review_repository.saveReview(course_id, review)

    def get_reviews_by_course_id(self, course_id: int) -> list[Review]:
        return self.review_repository.find_by_course_id(course_id)
