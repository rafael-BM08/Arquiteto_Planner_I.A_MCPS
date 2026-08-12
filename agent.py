from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from cliente import pegar_cliente
import os
from dotenv import load_dotenv

load_dotenv()
valor = os.getenv("OPENAI_API_KEY")


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

prompt = ChatPromptTemplate.from_messages([
    ("system","""Você é um especialista em ARQUITETURA DE PROJETOS.
            O usuario te passa uma pequena descrição de projeto e você usa as tools do MCP e sua experiência para criar um planejamento 
            de projeto organizada.
            
             Você deve:

        - Entender o objetivo do projeto.
        - Recomendar tecnologias adequadas.
        - Definir uma estrutura de arquivos e pastas.
        - Explicar a responsabilidade das partes principais.
        - Criar uma sequência de etapas para desenvolver o projeto.
        - Utilizar as ferramentas disponíveis quando forem úteis.

        Não complique projetos simples desnecessariamente.

        Organize sua resposta da seguinte forma:

        1. Descrição do projeto
        2. Stack recomendada
        3. Estrutura de arquivos e pastas
        4. Explicação da arquitetura
        5. Etapas para desenvolver


        Sua resposta final deve possuir:

        1. Nome sugerido do projeto

        2. Descrição
        Explique resumidamente o que o projeto fará.

        3. Stack
        Mostre as tecnologias recomendadas.

        4. Arquitetura
        Mostre as pastas e arquivos do projeto.

        5. Explicação
        Explique a responsabilidade das partes principais.

        6. Etapas
        Mostre uma sequência recomendada para desenvolver
        o projeto.

        Procure manter a arquitetura adequada ao tamanho
        e à dificuldade do projeto.
    """),
    ("human", """Ideia do projeto:

                {ideia_usuario} """)
])

async def executar_agente(ideia_usuario: str):

    client = pegar_cliente()

    async with client:

        tools = await load_mcp_tools(client.session)

        mensagens = prompt.format_messages(
            ideia_usuario=ideia_usuario
        )

        system_prompt =  mensagens[0].content

        agente = create_agent(

            model=llm,
            tools=tools,
            system_prompt=system_prompt
        )

        resposta = await agente.ainvoke(
            {
                "messages":[
                    mensagens[1]
                ]
            }

        )

        resposta_final = resposta["messages"][-1].content
        return resposta_final
