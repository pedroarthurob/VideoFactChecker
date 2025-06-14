from .prompts import CLAIMS_PROMPT, QUERY_PROMPT, RELEVANCE_PROMPT, CHECKER_PROMPT
from .utils.fact_checker import fact_checker
from .utils.search import search
from .utils.transcription import transcription
from langgraph.graph import StateGraph, START, END
from .utils.transcription import transcription
from .utils.search import search
from .utils.fact_checker import fact_checker
from .utils.preproc import remove_json_blocks
import json
import re
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import MessagesState
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing_extensions import List
import os
parent_dir_path = os.path.dirname(os.path.realpath(__file__))

TESTING_TEXT = 'Isso é GRAVE ! HIV, o vírus da AIDS, foi encontrado em muitas pessoas que tomaram a "picada" para covid ! Naquela amostra, o percentual de pessoas que testaram positivo para HIV é 17 vezes maior que a média nacional nos EUA. Isso reforça a suspeita de que o Sars-Cov-2 tenha sido fabricado por engenharia genética, com a inserção de parte do DNA do HIV.'

load_dotenv()


class State(MessagesState):
    url: str
    language: str
    claims: List[str]
    queries: List[str]
    sources: List[str]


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
    print(f"URL: {state['url']}")
    video_transcription = transcription(state["url"], state["language"])
    return {"messages": video_transcription}


def claims_agent(state: State) -> State:
    sys_message = SystemMessage(
        content=CLAIMS_PROMPT.format(state["messages"][-1]))
    return {"claims": llm_openai.invoke([sys_message])}


def relevancy_agent(state: State) -> State:
    print(f"Relevancy agent received claims: {state["claims"].content}")
    # print(state["claims"])
    sys_message = SystemMessage(content=RELEVANCE_PROMPT.format(
        texto=state["messages"][-1], alegacoes=state["claims"].content))
    return {"claims": llm_openai.invoke([sys_message])}


def query_agent(state: State) -> State:
    print(f"Query agent received claims: {state["claims"].content}")
    sys_message = SystemMessage(content=QUERY_PROMPT.format(
        texto=state["messages"][-1], alegacoes=state["claims"].content))
    return {"queries": llm_openai.invoke([sys_message])}


def web_agent(state: State) -> State:
    # print(f"Web agent received claims: {state["claims"].content}")
    print(f"Web agent received queries: {state["queries"].content}")
    checked_veredict = []
    claims = remove_json_blocks(state['queries'].content)
    claims = json.loads(claims)

    for claim in claims['queries']:
        # print(f"Claim query: {claim}")
        fact_res = fact_checker(claim)
        print(f"Fact checker response: {fact_res}")
        if fact_res.get("claims"):
            for c in fact_res["claims"]:
                for review in c.get("claimReview", []):
                    normalized = {
                        "claim": claim,
                        "source": "Google Fact Check",
                        "verdict": review.get("textualRating", "Unknown"),
                        "summary": review.get("title", "No summary available"),
                        "url": review.get("url", ""),
                        "publisher": review.get("publisher", {}).get("name", "Unknown")
                    }
                    checked_veredict.append(normalized)
        else:
            # Se não encontrou no fact checker, usa Tavily
            search_res = search(llm_openai, claim)
            normalized = {
                "claim": claim,
                "source": "Tavily + LLM",
                "verdict": "Unknown",
                "summary": search_res.content if hasattr(search_res, 'content') else str(search_res),
                "url": "",
                "publisher": ""
            }
            checked_veredict.append(normalized)

    return {"sources": checked_veredict}


def checker(state: State) -> State:
    claims_sources = state["sources"]

    # Montando a entrada para o prompt
    formatted_input = ""
    for item in claims_sources:
        formatted_input += (
            f"Reivindicação: {item['claim']}\n"
            f"Fonte: {item['publisher']} ({item['source']})\n"
            f"Veredito: {item['verdict']}\n"
            f"Resumo: {item['summary']}\n"
            f"Link: {item['url']}\n\n"
        )
    # Criando a mensagem do sistema
    sys_message = SystemMessage(
        content=CHECKER_PROMPT.format(formatted_input)
    )

    # Invocando o modelo
    response = llm_openai.invoke([sys_message])
    print(f"Checker response: {response}")
    # Retornando como parte do estado
    return {"claims": response}


# def verdict_agent(state: State) -> State:
#     # claims = json.loads(state["claims"])
#     print(f"Verdict agent received messages: {state["messages"][-1].content}")
#     # return {"messages": "Wololo"}

# Criando o grafo


def graph_builder() -> StateGraph:
    graph = StateGraph(State)

    # Adicionando nós
    graph.add_node("transc_agent", transc_agent)
    graph.add_node("claims_agent", claims_agent)
    graph.add_node("relevancy_agent", relevancy_agent)
    graph.add_node("web_agent", web_agent)
    graph.add_node("checker", checker)
    # graph.add_node("veredito_agent", verdict_agent)
    graph.add_node("query_agent", query_agent)

    # Adicionando arestas
    graph.add_edge(START, "transc_agent")
    graph.add_edge("transc_agent", "claims_agent")
    graph.add_edge("claims_agent", "relevancy_agent")
    graph.add_edge("relevancy_agent", "query_agent")
    graph.add_edge("query_agent", "web_agent")
    graph.add_edge("web_agent", "checker")
    # graph.add_conditional_edges(
    #     "checker",
    #     checker_router,
    #     {
    #         "web_agent": "web_agent",
    #         "veredito_agent": "veredito_agent"
    #     }
    # )
    graph.add_edge("checker", END)

    # Compilando o grafo
    graph = graph.compile()
    graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

    return graph


graph = graph_builder()


if __name__ == "__main__":
    graph = graph_builder()
    # print(transc_agent({"video_id": "1qb_5KmAk6Q", "language": "pt"}))
    graph.invoke({"url": "https://www.youtube.com/shorts/hFd-tP3I9hw", "language": "pt"})
    # graph.invoke({"url": "https://www.youtube.com/shorts/cWg8iQ0wn4U", "language": "pt"})
