from pydantic import BaseModel
from typing import List

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    websearch: bool


from fastapi import FastAPI
from ai_agent import get_response_from_ai_agent
app = FastAPI(title="Chatbot")

@app.post("/chat")
def chat_endpoint(request: RequestState):
    """


    """

    llm_id = request.model_name
    query = request.messages[-1]
    allow_search = request.websearch
    system_prompt = request.system_prompt
    provider = request.model_provider

    response=get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider)
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)

