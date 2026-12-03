from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model = "openai/gpt-oss-20b")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "Write a joke on {topic} \n",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template = "Explain the following joke - {text}",
    input_variables=['text']
)

joke_gen_chain = RunnableSequence(prompt1, llm, parser)
parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explain': RunnableSequence(prompt2, llm, parser)
})
chain = RunnableSequence(joke_gen_chain, parallel_chain)
print(chain.invoke({'topic':'AI'}))