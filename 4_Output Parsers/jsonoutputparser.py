from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="zai-org/GLM-5.3",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)
parser = JsonOutputParser()

template = PromptTemplate(
    template = 'Give me 5 facts about {topic} \n {format_instruction}',
    input_variables = [],
    partial_variables={'format_instruction':parser.get_format_instruction()}
)

chain = template | llm | parser
result = chain.invoke({'topic':'black hole'})
print(result)
