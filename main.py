from agent import executar_agente
import asyncio


async def main():
    ideia = input("Ideia de projeto: ")

    resposta = await executar_agente(ideia)

    print("\n")
    print(resposta)

if __name__ == "__main__":
     asyncio.run(main())