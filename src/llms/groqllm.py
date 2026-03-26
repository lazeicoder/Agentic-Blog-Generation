from langchain_groq import ChatGroq
import os 
from dotenv import load_dotenv 

class GroqLLM:
    def __init__(self):
        load_dotenv()

    def get__llm(self):
        try: 
            os.environ["GROQ_API_KEY"] = self.groq_api_key = os.getenv("GROQ_API_KEY")
            llm_model = ChatGroq(
                api_key=self.groq_api_key,
                model="llama-3.1-8b-instant"
            )
            return llm_model
        except Exception as e:
            raise ValueError(f"Error occurred while initializing GroqLLM: {e}")