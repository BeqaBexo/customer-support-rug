import os
from anthropic import Anthropic
from typing import List, Dict
from dotenv import load_dotenv
from .ui.prompts import SYSTEM_PROMPT

load_dotenv()

class RAGEngine:
    def __init__(self, vectorstore):
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.vectorstore = vectorstore
        self.model = "claude-sonnet-4-20250514"
        
    def retrieve_context(self, query: str, k: int = 5) -> List[str]:
        docs = self.vectorstore.similarity_search(query, k=k)
        return [doc.page_content for doc in docs]
    
    def generate_response(self, query: str, context: List[str]) -> str:
        context_text = "\n\n".join([f"დოკუმენტი {i+1}:\n{doc}" 
                                     for i, doc in enumerate(context)])
        
        prompt = SYSTEM_PROMPT.format(context=context_text, query=query)

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def query(self, question: str) -> Dict:
        context = self.retrieve_context(question)
        response = self.generate_response(question, context)
        return {
            "question": question,
            "answer": response,
            "sources": context
        }