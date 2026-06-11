from apscheduler.schedulers.asyncio import AsyncIOScheduler

from datetime import datetime, timezone
import logging

from ..core.service.course_service_impl import CourseServiceImpl
from ..core.repository.in_memory_datastore import InMemoryDataStore
from ..core.domain.review import Review
from ..core.domain.user import User
from ..core.constant.review_type import ReviewType
from ..core.llm.ollama_provider import OllamaProvider

apscheduler = AsyncIOScheduler()

course_service = CourseServiceImpl(InMemoryDataStore())
llm_provider = OllamaProvider()


async def generate_review_summary():

    print("Starting Review Summary generation job")
    courses = course_service.get_courses()
    for course in courses:

        bot_review = list(filter(is_bot_review, course.reviews))
    
        user_reviews = list(filter(is_user_review, course.reviews))
        user_reviews = sorted(user_reviews, key= lambda review: review.timestamp, reverse=True)
        if (user_reviews and not bot_review) or (user_reviews and bot_review and user_reviews[0].timestamp > bot_review[0].timestamp):
            # calculate new review summary
            review_summary = await llm_provider.generate_summary(user_reviews)
            print("Summary: ", review_summary)
            user_reviews.append(Review(
                                     id = 0, 
                                     text = review_summary, 
                                     type = ReviewType.BOT,
                                     author = User(0, "BOT"),
                                     timestamp = datetime.now(timezone.utc)))
            course.reviews = user_reviews
                                   

def is_user_review(review: Review) -> bool:
    return review.type == ReviewType.USER

def is_bot_review(review: Review) -> bool:
    return review.type == ReviewType.BOT


apscheduler.add_job(generate_review_summary, 'interval', seconds=5, id='GenerateReviewSummary')

