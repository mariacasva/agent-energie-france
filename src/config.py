import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()                            # lit GROQ_API_KEY dans .env
MODEL = "openai/gpt-oss-20b"
llm = ChatGroq(model=MODEL, temperature=0, max_retries=3)

PAUSE = 2   # secondes entre deux questions pendant l'évaluation, pour rester sous la limite par minute

if __name__ == "__main__":
    print(llm.invoke("Dis bonjour en une phrase.").content)