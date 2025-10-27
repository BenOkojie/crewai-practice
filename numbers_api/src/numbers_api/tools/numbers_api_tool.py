from crewai.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field
import requests

class NumbersApiTool(BaseModel):
    """Input schema for NumbersApiTool."""
    number: int = Field(..., description="The number to get a fact about.")
    type: str = Field(
        default="trivia",
        description="The type of number fact to retrieve. Options are 'trivia', 'math', 'date', or 'year'."
    )
    day: Optional[str] = Field(
        default=None,
        description="The day of the month (1-31) for 'date' type facts."
    )

class NumbersApiTool(BaseTool):
    name: str = "This is a Numbers API tool."
    description: str = (
        "it takes a number and returns a fact about it based on the type of number. ig number is a date then the optional day field is required."
    )
    args_schema: Type[BaseModel] =NumbersApiTool

    def _run(self, number: int, type: str) -> str:
        url = f"http://numbersapi.com/{number}/{type}"
        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an error for bad responses
            return response.text
        except requests.RequestException as e:
            return f"Error fetching data from Numbers API: {str(e)}"
        
