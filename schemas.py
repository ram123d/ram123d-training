from pydantic import BaseModel, ConfigDict, Field


class studentmarkscreate(BaseModel):
    name: str
    coursename: str
    html: int = Field(ge=0, le=100)
    css: int = Field(ge=0, le=100)
    javascript: int = Field(ge=0, le=100)
    python: int = Field(ge=0, le=100)
    react: int = Field(ge=0, le=100)


class studentmarksResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    name:str
    coursename:str
    html:int
    css:int
    javascript:int
    python:int
    react:int
    total:int
    avg:int
    grade:str
    result:str
    