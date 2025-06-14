from typing_extensions import List
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import MessagesState
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from src.utils import transcription
from utils.search import search

load_dotenv()

class State(MessagesState):
    video_id: str
    language: str
    claims: List[str]
    

# Instanciando LLM
llm_gemini = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.0
)

llm_openai = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.0
)

# Criando nós
def transc_agent(state: State) -> State:
    video_transcription = transcription(state["video_id"], state["language"])
    return {"messages": video_transcription}


def claims_agent(state: State) -> State:
    return {"messages": "Wololo"}


def relevancy_agent(state: State) -> State:
    return {"messages": "Wololo"}


def web_agent(state: State) -> State:
    search(llm_openai, state["claims"])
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
    graph.add_node("verdict_agent", verdict_agent)

    # Adicionando arestas
    graph.add_edge(START, "transc_agent")
    graph.add_edge("transc_agent", "claims_agent")
    graph.add_edge("claims_agent", "relevancy_agent")
    graph.add_edge("relevancy_agent", "web_agent")
    graph.add_edge("relevancy_agent", "checker")
    graph.add_edge("web_agent", "checker")
    graph.add_edge("checker", "verdict_agent")
    graph.add_edge("verdict_agent", END)

    # Compilando o grafo
    graph = graph.compile()
    graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

    return graph

if __name__ == "__main__":
    graph = graph_builder()
