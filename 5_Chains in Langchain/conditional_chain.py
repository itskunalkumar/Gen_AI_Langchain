from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model = "openai/gpt-oss-20b")
parser1 = StrOutputParser()

class Feedback(BaseModel):
    sentiment:Literal['Positive', 'Negative'] = Field(description = "'Give the sentiment of the feedback")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template = "Classify the sentiment of the following feedback text into positive or negative \ n {feedback} \n {format_instructions}",
    input_variables=['feedback'],
    partial_variables={'format_instructions': parser2.get_format_instructions()}
) 

classifier_chain = prompt1 | llm | parser2

prompt2 = PromptTemplate(
    template = "Write an appropriate to this positive feedback \n {feedback}",
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template = "Write an appropriate to this negative feedback \n {feedback}",
    input_variables=['feedback']
)

branch_chain  = RunnableBranch(
    (lambda x:x.sentiment == 'Positive', prompt2 | llm | parser1),
    (lambda x:x.sentiment == 'Negative', prompt3 | llm | parser1),
     RunnableLambda (lambda x: "Could not find sentiment")
)

chain = classifier_chain | branch_chain
result = chain.invoke({"feedback":"This is a wrost phone"})
print(result)
chain.get_graph().print_ascii()