import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
from typing import List


class Story(BaseModel):
    name: str

    model_config = ConfigDict(from_attributes=True)


class Stories(BaseModel):
    stories: List[Story]

    model_config = ConfigDict(from_attributes=True)


app = FastAPI()

origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)  # lets the FE access the backend and will block other requests

memory_db = {"stories": []}


@app.get("/")
async def home():
    return {"message": "Welcome to the AO3 API"}


@app.get("/stories", response_model=Stories)
def get_stories():
    print(memory_db["stories"])
    return Stories(stories=memory_db["stories"])


# returns as JSON


@app.post("/stories", response_model=Story)
def add_story(story: Story):
    memory_db["stories"].append(story)
    print(memory_db["stories"])
    return story


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
