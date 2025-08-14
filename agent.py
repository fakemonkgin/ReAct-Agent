from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_experimental.tools.python.tool import PythonAstREPLTool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain import hub
from langchain.memory import ConversationBufferMemory
from langchain.agents import AgentExecutor
from langchain.agents.output_parsers import ReActSingleInputOutputParser
from langchain.agents.format_scratchpad import format_log_to_str
from langchain_core.agents import AgentAction, AgentFinish

def create_agent(api_key, max_iterations=3):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.9, api_key=api_key)
    prompt = hub.pull("hwchase17/react")
    
    # 添加长期记忆
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    
    python_repl_tool = Tool(
        name="Python REPL",
        func=PythonAstREPLTool().run,
        description="Execute Python code."
    )
    wikipedia_tool = Tool(
        name="Wikipedia",
        func=WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper()).run,
        description="Search Wikipedia."
    )
    duckduckgo_tool = Tool(
        name="DuckDuckGo Search",
        func=DuckDuckGoSearchRun().run,
        description="General web search."
    )
    tools = [python_repl_tool, wikipedia_tool, duckduckgo_tool]
    
    # 创建支持记忆的agent
    agent = create_react_agent(llm, tools, prompt)
    
    # 自定义执行器以捕获中间步骤
    def parse_output(output):
        if isinstance(output, AgentFinish):
            return output
        else:
            actions = []
            for action in output:
                if isinstance(action, AgentAction):
                    actions.append(action)
                else:
                    actions.append(AgentAction(
                        tool=action["tool"],
                        tool_input=action["tool_input"],
                        log=action["log"]
                    ))
            return actions
    
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memory,
        handle_parsing_errors=True,
        max_iterations=max_iterations,
        return_intermediate_steps=True,  # 返回中间步骤
        verbose=True
    )
    return executor
