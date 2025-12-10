import logging
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

logging.basicConfig(level=logging.INFO)
logging.info('Agent execution started...')

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    

llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

research_agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
query = input("What can i help you research? ")
raw_response = research_agent_executor.invoke({"query": query})

try:
    structured_response = parser.parse(raw_response.get("output")[0]["text"])
    print(structured_response)

    # --- Custom Feature by Shashank: Dual File Save (TXT + JSON) ---
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_filename = f"research_output_{timestamp}"

    # Save as TXT
    with open(base_filename + ".txt", "w", encoding="utf-8") as txt_file:
        txt_file.write(str(structured_response))

    # Save as JSON
    with open(base_filename + ".json", "w", encoding="utf-8") as json_file:
        json.dump(structured_response.model_dump(), json_file, indent=4)

    print(f"Research saved as {base_filename}.txt and {base_filename}.json")

except Exception as e:
    print("Error parsing response", e, "Raw Response - ", raw_response)