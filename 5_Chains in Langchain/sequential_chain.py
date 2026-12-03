from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser 
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")
prompt1 = PromptTemplate(
    template = "Genearate a detailed report on {topic}",
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = "Genearate a 5 pointer summary from the following text \n {text}",
    input_variables = ['topic']
)

parser = StrOutputParser()
chain = prompt1 | llm | parser | prompt2 | llm | parser

result = chain.invoke({"topic":"Unemployement of India"})
print(result)
chain.get_graph().print_ascii()