from fastmcp import FastMCP
import asyncio

servidor_mcp = FastMCP("ferramentas")

@servidor_mcp.tool()
async def escolher_stack(tipo_projeto: str):
    """ Essa ferramenta será para escolher o stack do projeto"""

    texto = tipo_projeto.lower()

    if "api" in texto:
        return {
            "backend": "FastAPI",
            "banco": "PostgreSQL",
            "testes": "Pytest"
        }
    elif "inteligencia artificial" in texto:
        return{
            "linguagem": "python",
            "framework": "selenium",
            "teste": " PydanticAI",
         }
    elif "automação" in texto:
        return{
            "linguagem": "Python",
            "automação": "Selenium",
            "teste": " PyTest",
        }
    elif "site" in texto:
        return{
            "backend": "FastAPI",
            "frontend": "React",
            "banco": "PostgreSQL"
        }
    elif "dados" in texto:
        return{
            "linguagem": "Python",
            "framework": "pandas",
            "graficos": "Matplotlib"
        }
    else:
        return{
            "linguagem": "Python",
            "estrutura": "padrao",
            "interface": "terminal"
        }


@servidor_mcp.tool()
async def gera_estrutura(tipo_projeto: str):
    """ Essa ferramenta será para gerar a estrutura dem um projeto"""

    tipo = tipo_projeto.lower()

    if "api" in tipo or "fastapi" in tipo:
        return {
            "arquivos": [
                "main.py",
                ".env",
                "requirements.txt"
            ],
            "pastas":[
                "routes",
                "models",
                "services",
                "database",
                "tests"
            ]
        }
    elif "dados" in tipo or "analisar dados" in tipo:
        return{
            "arquivos":[
                "main.py",
                "dados.py",
                "requirements.txt",
                "env"
            ],
            "pastas":[
                "dados",
                "tests"
            ]
        }
    elif "agente" in tipo or "assistente" in tipo:
        return{
            "arquivos":[
                "agente.py",
                "env",
                "requirements.txt",
                "main.py"
            ],
            "Pastas":[
                "prompts",
                "tests",
                "tools"
            ]
        }
    else:
        return{
            "arquivos":[
                "main.py",
                "env",
                "requeriments.txt"  
            ],
            "pastas":[
                "tests",
            ]

        }

@servidor_mcp.tool()
async def gera_etapas(tipo_projeto: str):
    """ Essa ferramenta será para gerar as etapas do projeto"""

    texto = tipo_projeto.lower()

    etapas = ["Criar ambiente virtual",
            "Instalar dependências",
            ]

    if "api" in texto:
        etapas.append("criar rotas de api")
        etapas.append("criar modelo de dados")
        etapas.append("criar os services")
    
    if "agente" in texto:
        etapas.append("criar estrutura de arquivos")
        etapas.append("Instanciar o modelo e chave apikey")
        etapas.append("Montar o prompt do agente")
        etapas.append("criar tools para agente")


    if "banco" in texto or "memoria" in texto:
        etapas.append("configura banco de dados")
    
    if "automação" in texto:
        etapas.append("Instalar selenium")
        
    etapas.append("Criar testes")
    etapas.append("Criar documentação no README")
        
    return etapas
        

    
if __name__ == "__main__":
    servidor_mcp.run(transport="stdio")


    



# iniciar servidor MCP