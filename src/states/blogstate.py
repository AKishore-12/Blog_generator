from typing import TypedDict
from pydantic import BaseModel, Field

class Blog(BaseModel):
    title:str = Field(description="The title of the blog post")
    content:str = Field(description="The main content of th blog post")

class BlogState(TypedDict):
    topic:str
    blog:Blog
    specified_language:str