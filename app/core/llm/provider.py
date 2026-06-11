from abc import ABC, abstractmethod

from ..domain.review import Review

class Provider(ABC):

    @abstractmethod
    def generate_summary(self, reviews: list[Review]) -> str:
        ...