from typing_extensions import List
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import MessagesState
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from src.utils.transcription import transcription
from src.utils.search import search
from src.prompts import *


load_dotenv()


class State(MessagesState):
    url: str
    language: str
    claims: List[str]


TESTING_TEXT = 'Isso é GRAVE ! HIV, o vírus da AIDS, foi encontrado em muitas pessoas que tomaram a "picada" para covid ! Naquela amostra, o percentual de pessoas que testaram positivo para HIV é 17 vezes maior que a média nacional nos EUA. Isso reforça a suspeita de que o Sars-Cov-2 tenha sido fabricado por engenharia genética, com a inserção de parte do DNA do HIV.'

# Instanciando LLM
llm_gemini = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.0
)

llm_openai = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.0
)


def checker_router(state: MessagesState):
    last_message = state["messages"][-1]
    if "WEB" in last_message:
        return "web_agent"
    else:
        return "veredito_agent"


# Criando nós
def transc_agent(state: State) -> State:
    print(f"Id: {state['url']}")
    video_transcription = transcription(state["url"], state["language"])
    return {"messages": video_transcription}


def claims_agent(state: State) -> State:
    sys_message = SystemMessage(
        content=CLAIMS_PROMPT.format(state["messages"][-1]))
    return {"claims": llm_openai.invoke([sys_message])}


def relevancy_agent(state: State) -> State:
    print(state["claims"])
    sys_message = SystemMessage(
        content=RELEVANCE_PROMPT.format(state["claims"]))
    return {"claims": llm_openai.invoke([sys_message])}


def web_agent(state: State) -> State:
    print(f"Web agent claims: {state["claims"]}")
    # search(llm_openai, state["claims"])
    return {"messages": "Wololo"}


def checker(state: State) -> State:
    return {"messages": "Wololo"}


def verdict_agent(state: State) -> State:
    return {"messages": "Wololo"}

# Criando o grafo


def graph_builder() -> StateGraph:
    graph = StateGraph(State)

    # Adicionando nós
    graph.add_node("transc_agent", transc_agent)
    graph.add_node("claims_agent", claims_agent)
    graph.add_node("relevancy_agent", relevancy_agent)
    graph.add_node("web_agent", web_agent)
    graph.add_node("checker", checker)
    graph.add_node("veredito_agent", verdict_agent)

    # Adicionando arestas
    graph.add_edge(START, "transc_agent")
    graph.add_edge("transc_agent", "claims_agent")
    graph.add_edge("claims_agent", "relevancy_agent")
    graph.add_edge("relevancy_agent", "web_agent")
    graph.add_edge("relevancy_agent", "checker")
    graph.add_edge("web_agent", "checker")
    graph.add_conditional_edges(
        "checker",
        checker_router,
        {
            "web_agent": "web_agent",
            "veredito_agent": "veredito_agent"
        }
    )
    graph.add_edge("veredito_agent", END)

    # Compilando o grafo
    graph = graph.compile()
    graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

    return graph


graph = graph_builder()


if __name__ == "__main__":
    graph = graph_builder()
    # print(transc_agent({"video_id": "1qb_5KmAk6Q", "language": "pt"}))
    graph.invoke(
        {"url": "https://www.youtube.com/shorts/hFd-tP3I9hw", "language": "pt"})
