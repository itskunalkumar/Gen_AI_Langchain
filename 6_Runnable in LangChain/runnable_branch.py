from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableBranch, RunnablePassthrough
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model = "openai/gpt-oss-20b")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "Write a detailed report on {topic} \n",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template= 'Summarize the following text \n {text}',
    input_variables=['text']
)
report_gen_chain = RunnableSequence(prompt1, llm, parser)
branch_chain = RunnableBranch(
    (lambda x: len(x.split())>500, RunnableSequence(prompt2, llm ,parser)),
    RunnablePassthrough()
)
chain  = RunnableSequence(report_gen_chain, branch_chain)
print(chain.invoke({'topic':'Russia vs. Ukraine'}))