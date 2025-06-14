from . import graph

from fastapi import FastAPI


app = FastAPI()


@app.get("/infovar")
def verify(url: str, language: str):
    invoker = graph.graph_builder()
    req = {"url": url, "language": language}
    invoker.invoke(req)

    # TODO: fill this message with needing information.
    return {"message": "something"}
