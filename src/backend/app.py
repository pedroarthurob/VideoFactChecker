import graph

from fastapi import FastAPI

app = FastAPI()


@app.get("/infovar")
async def verify(url: str = "", language: str = "pt"):
    invoker = graph.graph_builder()
    r = {"url": url, "language": language}
    print("============ ", r)
    invoker.invoke(r)

    return {"message": "OK"}
