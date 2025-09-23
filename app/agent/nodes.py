from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, AIMessage, ToolMessage
from .llm import llm
from .prompts import PERSONA_PROMPT
from .state import StateSchema, SummarySchema

def chat_node(state: StateSchema) -> StateSchema:
  '''
  Main chat node that handles user messages and generates AI responses
  '''
  # Pega as mensagens e o resumo do estado
  messages = state.get('messages', [])
  summary = state.get('summary', {})
  
  # Se for a primeira mensagem, adiciona a mensagem de sistema com o prompt da persona
  if not any(isinstance(msg, SystemMessage) for msg in messages):
    system_message = SystemMessage(content=PERSONA_PROMPT)
    messages = [system_message] + messages
  
  # Armazena a resposta da LLM após invocá-la com as mensagens
  response = llm.invoke(messages)

  updated_summary = summary.copy()

  for message in reversed(messages[-10:]):  # Olha as últimas 10 mensagens por resultados de ferramentas
    if isinstance(message, ToolMessage):
      updated_summary = _update_summary(message.content, updated_summary)
  
  # Debug: Mostra a resposta da IA
  if hasattr(response, 'content') and response.content:
    print(f'\nAI: {response.content}')

  # Debug: Mostra o resumo atual
  print(f'Resumo atual: {updated_summary}')
  
  return {
    'messages': messages + [response],
    'summary': updated_summary,
  }

def _update_summary(tool_result: str, summary_info: SummarySchema) -> SummarySchema:
  """Update patient info based on tool execution result."""
  updated_info = summary_info.copy()

  # Atualiza as informações do paciente com base no resultado da ferramenta
  if tool_result.startswith('STORE_NAME:'):
    updated_info['name'] = tool_result.replace('STORE_NAME:', '').strip()
  
  elif tool_result.startswith('STORE_PROBLEM:'):
    updated_info['main_problem'] = tool_result.replace('STORE_PROBLEM:', '').strip()
  
  elif tool_result.startswith('STORE_SYMPTOMS:'):
    updated_info['symptoms'] = tool_result.replace('STORE_SYMPTOMS:', '').strip()
  
  elif tool_result.startswith('STORE_FREQUENCY:'):
    updated_info['frequency'] = tool_result.replace('STORE_FREQUENCY:', '').strip()
  
  elif tool_result.startswith('STORE_DURATION:'):
    updated_info['duration'] = tool_result.replace('STORE_DURATION:', '').strip()
  
  elif tool_result.startswith('STORE_INTENSITY:'):
    updated_info['intensity'] = tool_result.replace('STORE_INTENSITY:', '').strip()
  
  elif tool_result.startswith('STORE_HISTORY:'):
    updated_info['medical_history'] = tool_result.replace('STORE_HISTORY:', '').strip()
  
  elif tool_result.startswith('STORE_ACTIONS:'):
    updated_info['taken_actions'] = tool_result.replace('STORE_ACTIONS:', '').strip()
  
  elif tool_result.startswith('Emergência identificada.'):
    updated_info['emergency'] = True

  return updated_info

def should_continue(state: StateSchema) -> str:
  '''
  Determine if the conversation should continue based on state.
  Should continue until all necessary information is collected or in case of an emergency.
  '''

  messages = state.get('messages', [])
  summary = state['summary']

  # Checa se há uma emergência
  if summary.get('emergency') == True:
    print("🚨 Emergência detectada! Finalizando...")
    return 'no' # Para a conversa

  required_fields = ['name', 'main_problem', 'symptoms', 'frequency', 'duration', 'intensity', 'history', 'taken_actions']
  collected_fields = [field for field in required_fields if summary.get(field)]

  print(f"Campos coletados: {len(collected_fields)}/{len(required_fields)}")

  if len(collected_fields) >= len(required_fields):
    return 'no' # Se todos os campos necessários foram coletados, para a conversa

  if messages:
    last_message = messages[-1]
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
      print("🔧 Tool calls detectados, indo para o nó de tools...")
      return 'yes'  # Vai para o nó de tools

  print('Aguardar a próxima interação do usuário...')
  return 'no' # Para a conversa