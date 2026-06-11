from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import Document, VectorStoreIndex, Settings

from .provider import Provider
from ..domain.review import Review

class OllamaProvider(Provider):

    
    async def generate_summary(self, reviews: list[Review]) -> str:

        prompt = """Provide a short extract of the provided reviews given by the end users.
        Start your answer with 'The users find the course' and answer briefly in a few sentences.

        """

        Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-base-en-v1.5")
        Settings.llm = Ollama(
            model="llama3.2:latest",
            context_window=8000,
        )

        documents = [Document(text=review.text) for review in reviews]
        vector_index = VectorStoreIndex.from_documents(documents)

        query_engine = vector_index.as_query_engine()
        response = await query_engine.aquery(prompt)
        
        return str(response)

