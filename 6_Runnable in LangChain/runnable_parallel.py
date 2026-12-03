from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence
from dotenv import load_dotenv
load_dotenv()

llm1 = ChatGroq(model = "openai/gpt-oss-20b")
llm2 = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "Genearte a tweet about {topic}",
    input_variables= ['topic']
)

prompt2 = PromptTemplate(
    template = "Genearte a linkedin post about \n {topic}",
    input_variables= ['topic']
)

chain  = RunnableParallel({
    'tweet': RunnableSequence(prompt1, llm1, parser),
    'linkedin': RunnableSequence(prompt2, llm2, parser)
})

result = chain.invoke({'topic':'AI'})
print(result['tweet'])
print(result['linkedin'])