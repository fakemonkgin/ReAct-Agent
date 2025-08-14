import streamlit as st
from agent import create_agent
import os
from dotenv import load_dotenv
import time

load_dotenv(override=True)

# 读取 Key
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    st.error("❌ 没有找到有效的 GOOGLE_API_KEY，请检查 .env 文件！")

st.title("🤖 ReAct Agent Web Demo")

# 初始化 session state
if "agent_executor" not in st.session_state:
    st.session_state.agent_executor = create_agent(API_KEY)
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thinking" not in st.session_state:
    st.session_state.thinking = False

# 显示历史消息
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "tool_usage" in message:
            st.json(message["tool_usage"], expanded=False)

# 用户输入处理
if prompt := st.chat_input("请输入你的问题"):
    # 添加用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 创建Agent回复占位符
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        tool_placeholder = st.empty()
        st.session_state.thinking = True
        
        full_response = ""
        tool_steps = []
        
        try:
            # 执行Agent
            result = st.session_state.agent_executor.invoke(
                {"input": prompt, "chat_history": st.session_state.messages}
            )
            
            # 处理中间步骤
            if "intermediate_steps" in result:
                for step in result["intermediate_steps"]:
                    if isinstance(step, tuple) and len(step) == 2:
                        thought, observation = step
                        
                        # 解析思考过程
                        if hasattr(thought, 'log'):
                            thought_text = thought.log.split("\n")[0].replace("Thought:", "").strip()
                        else:
                            thought_text = str(thought)
                        
                        # 显示工具使用
                        tool_step = {
                            "step": len(tool_steps) + 1,
                            "thought": thought_text,
                            "tool": getattr(thought, 'tool', 'N/A'),
                            "input": str(getattr(thought, 'tool_input', 'N/A')),
                            "observation": observation[:500] + "..." if len(observation) > 500 else observation
                        }
                        tool_steps.append(tool_step)
                        
                        # 更新显示
                        tool_placeholder.json(tool_steps, expanded=False)
                        message_placeholder.markdown(f"🤔 **思考中**... 步骤 {len(tool_steps)}")
                        time.sleep(1)  # 让用户看到思考过程
            
            # 显示最终结果
            full_response = result.get('output', '没有获得答案')
            message_placeholder.markdown(full_response)
            
        except Exception as e:
            full_response = f"⚠️ 处理出错: {str(e)}"
            message_placeholder.markdown(full_response)
        
        finally:
            st.session_state.thinking = False
    
    # 保存完整对话
    assistant_message = {"role": "assistant", "content": full_response}
    if tool_steps:
        assistant_message["tool_usage"] = tool_steps
    st.session_state.messages.append(assistant_message)

# 显示等待状态
if st.session_state.thinking:
    st.spinner("Agent正在思考中...")