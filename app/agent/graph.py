from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from .tools import tools
from .nodes import chat_node, StateSchema, should_continue

graph = StateGraph(StateSchema)

# Adicionando nós ao grafo
tool_node = ToolNode(tools)
graph.add_node('chat', chat_node)
graph.add_node('tools', tool_node)

# Adicionando arestas para definir o fluxo
graph.add_edge(START, 'chat')   
graph.add_conditional_edges(
  'chat',
  should_continue,
  {
    'yes': 'tools',
    'no': END 
  }
)
graph.add_edge('tools', 'chat')

agent = graph.compile()