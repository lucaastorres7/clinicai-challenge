from langchain_core.tools import tool

@tool
def store_name(name: str):
  '''
  Esta função é usada para armazenar o nome do paciente no estado assim que lhe for dito. Para que o atendimento possa ser mais personalizado, fazendo o paciente se sentir mais confortável.

  Args:
    name (str): Nome do paciente
  '''

  return f'STORE_NAME:{name}'

@tool
def store_problem(problem: str):
  '''
  Esta função é usada para armazenar o problema do paciente no estado. Para que esteja sempre visível para a IA, e ela possa referenciar o problema ao longo da conversa. Além de ser usada no resumo para posterior análise médica.

  Args:
    problem (str): Problema do paciente
  '''
  return f'STORE_PROBLEM:{problem}'

@tool
def store_symptoms(symptoms: str):
  '''
  Esta função é usada para armazenar os sintomas do paciente no estado.

  Args:
    symptoms (str): Lista de sintomas do paciente
  '''
  return f'STORE_SYMPTOMS:{",".join(symptoms)}'

@tool
def store_frequency(frequency: str):
  '''
  Esta função é usada para armazenar a frequência que o paciente vem sentindo esses sintomas no estado.
  Args:
    frequency (str): Frequência dos sintomas
  '''
  return f'STORE_FREQUENCY:{frequency}'

@tool
def store_duration(duration: str):
  '''
  Esta função é usada para armazenar a duração que o paciente vem sentindo esses sintomas no estado.

  Args:
    duration (str): Duração dos sintomas
  '''
  return f'STORE_DURATION:{duration}'

@tool
def store_intensity(intensity: str):
  '''
  Esta função é usada para armazenar a intensidade dos sintomas do paciente no estado.

  Args:
    intensity (str): Intensidade dos sintomas
  '''
  return f'STORE_INTENSITY:{intensity}'

@tool
def store_history(history: str):
  '''
  Esta função é usada para armazenar o histórico relevante do paciente no estado baseado no problema que foi contado.
  
  Args:
    history (str): Histórico relevante do paciente
  '''
  return f'STORE_HISTORY:{history}'

@tool
def store_taken_actions(actions: str):
  '''
  Esta função é usada para armazenar as ações que o paciente já tomou em relação ao seu problema.

  Args:
    actions (str): Ações tomadas pelo paciente
  '''
  return f'STORE_ACTIONS:{actions}'

@tool
def handle_emergency():
  '''
  Esta função é usada para lidar com situações de emergência, como dor no peito, dificuldade para respirar, desmaios, etc. Ela deve ser acionada pela IA quando identificar que o paciente está em uma situação de emergência.
  '''
  return 'Emergência identificada.'

tools = [store_name, store_problem, store_symptoms, store_frequency, store_duration, store_intensity, store_history, store_taken_actions, handle_emergency]