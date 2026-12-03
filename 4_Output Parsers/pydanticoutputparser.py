from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="zai-org/GLM-5.3",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name:str = Field(description="name of the Person")
    age:int = Field(description="Age of the Person")
    city:str = Field(description="Name of the city the person belongs to")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template = 'Genearate the name, age and city of a fiction {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
) 
chain = template | model | parser
result = chain.invoke({"place":"Indian"})
print(result)