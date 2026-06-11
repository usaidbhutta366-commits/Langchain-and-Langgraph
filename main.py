from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

from langchain_core import __version__ as core_version
from importlib.metadata import version
lg_version = version("langgraph")
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate

print(f"LangChain Core version: {core_version}")
print(f"Langgraph version: {lg_version}")


def exercise_first_chain():
    prompt=ChatPromptTemplate.from_template("create a marketing tagline for a product name '{product}'targeting'{audience}'.")
    model=ChatAnthropic(model="claude-sonnet-4-5-20250929", temperature=0.7)
    parser=StrOutputParser()

    chain=prompt | model | parser

    result=chain.invoke({"product": "AI course", "audience": "developers"})
    print(f"Marketing tagline: {result}")
if __name__ == "__main__":
    exercise_first_chain()    


  




