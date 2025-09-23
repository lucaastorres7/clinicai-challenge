from typing import Annotated, Sequence, TypedDict
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, AIMessage
from langgraph.graph.message import add_messages

# Esquema do resumo
class SummarySchema(TypedDict):
  name: str
  main_problem: str
  symptoms: Sequence[str]
  frequency: str
  duration: str
  intensity: str
  history: str
  taken_actions: str
  emergency: bool = False

# Esquema do estado
class StateSchema(TypedDict):
  summary: SummarySchema
  messages: Annotated[Sequence[BaseMessage], add_messages]