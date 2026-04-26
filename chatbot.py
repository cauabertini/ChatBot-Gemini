from dotenv import load_dotenv
from google import genai

load_dotenv()

cliente = genai.Client()

print("=== Bem-Vindo ao Gemini Bot ===")

while True:
    pergunta = input("Como posso te ajudar hoje (digite 'sair' para encerrar):  ")

    if pergunta.lower() == "sair":
        print("Encerrando...")
        break

    instrucao = "Você é um assistente que responde sempre em português do Brasil."

    resposta = cliente.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"{instrucao}\n\nPergunta: {pergunta}"
    )

    print(resposta.text)
    
    