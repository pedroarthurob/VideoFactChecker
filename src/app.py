from src import graph

from fastapi import FastAPI

app = FastAPI()


@app.route("/infovar")
def verify(url: str, language: str = "pt"):
    invoker = graph.graph_builder()
    request = {"url": url, "language": language}
    invoker.invoke(request)
