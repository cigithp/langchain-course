from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()


information = """
Barack Hussein Obama II[a] (born August 4, 1961) is an American politician who was the 44th president of the United States from 2009 to 2017. A member of the Democratic Party, he was the first African American president in American history. Obama previously served as a U.S. senator representing Illinois from 2005 to 2008 and as an Illinois state senator from 1997 to 2004.
"""

summary_template = """
 given the information {information} about a person from, I want you to create: 
  1. a short summary
  2. two interesting facts about them
"""
summary_prompt_template = PromptTemplate(
    input_variables=["information"], template=summary_template
)
llm = ChatOpenAI(temperature=0, model="gpt-5")
chain = summary_prompt_template | llm | StrOutputParser()
response = chain.invoke(input={"information": information})

print(response)
