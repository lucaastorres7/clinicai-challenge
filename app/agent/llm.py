from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from .tools import tools

load_dotenv()

llm = ChatGoogleGenerativeAI(model='gemini-1.5-flash').bind_tools(tools)