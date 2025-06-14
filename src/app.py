from fastapi import FastAPI
from . import graph


app = FastAPI()


@app.get("/analyze")
def verify(url: str, language: str):
    invoker = graph.graph_builder()
    req = {"url": url, "language": language}

    # TODO: fill this message with needing information.
    return invoker.invoke(req)
