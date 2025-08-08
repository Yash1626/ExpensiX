from langchain_cohere import ChatCohere
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os


load_dotenv()
COHERE_API_KEY = os.getenv("COHERE_API_KEY")


def get_llm():
    return ChatCohere(
        temperature=0,
        cohere_api_key=COHERE_API_KEY
    )


categorize_prompt = PromptTemplate.from_template("""
You are a smart expense classifier. 
Given an expense description, return the most suitable category from:
Food, Travel, Shopping, Health, Utilities, Education, Entertainment, Other.

Respond with only the category name.

Description: {description}
""")


def categorize_expense(description):
    llm = get_llm()
    chain = LLMChain(llm=llm, prompt=categorize_prompt)
    result = chain.run(description=description)
    return result

if __name__=="__main__":
    result = categorize_expense("Black color coffee with roasted beans")
    print(result)