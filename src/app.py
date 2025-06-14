from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import graph


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/analyze")
def verify(url: str, language: str):
    invoker = graph.graph
    req = {"url": url, "language": language}

    # TODO: fill this message with needing information.
    return invoker.invoke(req)
