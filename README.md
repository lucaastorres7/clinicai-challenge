# Desafio ClinicAI - 🤖 Agente de Triagem

Este projeto é uma solução para o desafio técnico do processo seletivo para Estágio Backend da ClinicAI, que consiste em criar um agente de IA para realizar triagens médicas iniciais via WhatsApp.

## 📝 Descrição

O objetivo é desenvolver um agente conversacional que, utilizando um Large Language Model (LLM), interage com usuários de forma empática e profissional para coletar informações estruturadas sobre seus sintomas.

## 🚀 Tecnologias Utilizadas

- **Backend:** Python
- **API:** FastAPI
- **Orquestração do Agente:** Langgraph
- **LLM:** Google Gemini 1.5 Flash
- **Banco de Dados:** MongoDB
- **Comunicação:** WhatsApp Cloud API

## ⚙️ Como Rodar o Projeto

1.  **Clone o Repositório**

    ```bash
    git clone https://github.com/lucaastorres7/clinicai-challenge.git
    cd clinicai-challenge
    ```

2.  **Crie e Ative o Ambiente Virtual**

    ```bash
    # Crie o ambiente
    python -m venv venv

    # Ative o ambiente (macOS/Linux)
    source venv/bin/activate
    ```

3.  **Instale as Dependências**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure as Variáveis de Ambiente**

    - Crie um arquivo chamado `.env` na raiz do projeto.
    - Copie o conteúdo do arquivo `.env.example` e preencha com suas credenciais.

5.  **Execute o Servidor**
    - Com o ambiente virtual ativado, execute o seguinte comando na raiz do projeto:
    ```bash
    fastapi dev app/main.py
    ```
    - A API estará disponível em `http://127.0.0.1:8000`.

## 👤 Autor

| <img src="https://avatars.githubusercontent.com/u/151575079?s=400&u=96fac0907f9100c143dc9f46242cacdf17af240f&v=4" alt="Lucas Torres" width="150" height="150"> |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Lucas Torres](https://github.com/lucaastorres7)                                                                                                               |
