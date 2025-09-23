from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from agent.graph import agent
from agent.nodes import StateSchema
from langchain_core.messages import HumanMessage, BaseMessage
import uuid

router = APIRouter()

# In-Memory store for chat sessions
sessions = {}

class ChatRequest(BaseModel):
  message: str
  session_id: Optional[str] = None

class ChatResponse(BaseModel):
  response: str
  session_id: str
  summary: Dict[str, Any]
  is_complete: bool

@router.post('/chat', response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
  '''
  Endpoint to handle chat messages. It manages sessions and interacts with the agent.
  '''

  try:
    # Gerar ou usar o session_id fornecido
    session_id = request.session_id or str(uuid.uuid4())

    # Recuperar ou inicializar o estado da sessão
    if session_id in sessions:
      state = sessions[session_id]
    else:
      state = {'messages': [], 'summary': {}}

    # Adicionar a mensagem do usuário ao estado
    user_message = HumanMessage(content=request.message)
    state['messages'].append(user_message)

    # Processar a mensagem através do agente
    result = agent.invoke(state)

    sessions[session_id] = result

    # Extrair a resposta da IA
    if result.get('messages'):
      for message in reversed(result['messages']):
        if (hasattr(message, 'content') and 
            message.content and 
            not (hasattr(message, 'tool_calls') and message.tool_calls)):
              ai_response = message.content
              break
      
      # Verificar se a triagem está completa
      summary = result.get('summary', {})
      required_fields = ['name', 'main_problem', 'symptoms', 'frequency', 'duration', 'intensity', 'history', 'taken_actions']
      collected_fields = [field for field in required_fields if summary.get(field)]
      is_complete = len(collected_fields) >= len(required_fields) or summary.get('emergency', False)
        
      return ChatResponse(
        response=ai_response,
        session_id=session_id,
        summary=summary,
        is_complete=is_complete
      )

  except Exception as e:
    raise HTTPException(status_code=500, detail=f"Erro ao processar mensagem: {str(e)}")