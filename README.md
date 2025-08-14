# 🤖 ReAct Agent Web Demo

一个基于 **LangChain + Google Gemini LLM** 的多工具智能问答 Agent，支持 Python 计算、Wikipedia 查询和 DuckDuckGo 搜索。  
用户可以通过 **网页界面实时提问**，Agent 会自动调用合适工具并返回答案，并展示完整的思考过程。

---

## 🛠 技术栈

- Python 3.11+  
- [LangChain](https://www.langchain.com/)  
- [Google Gemini LLM](https://ai.google/experiments/generative-language)  
- [Streamlit](https://streamlit.io/)  
- Wikipedia 查询工具  
- DuckDuckGo 搜索工具  
- Python Ast REPL 执行 Python 代码  

---

## 🔹 功能特点

1. **多工具 Agent**：自动选择使用 Python、Wikipedia 或 Web 搜索工具来回答问题。  
2. **思考过程可视化**：实时展示 Agent 的决策过程（Thought/Action/Observation）。  
3. **长期对话记忆**：保存完整的对话上下文，支持多轮复杂问答。  
4. **实时交互**：Streamlit 网页界面，用户可直接输入问题并获取答案。  
5. **简洁模块化**：`agent.py` 负责 Agent 初始化，`app.py` 提供网页交互。  
6. **支持复杂问题**：Python REPL 工具可用于计算、数据处理和编程问题。

---

## 🚀 安装与运行

### 1. 克隆仓库

```bash
git clone <your-repo-url>
cd <repo-folder>
```

### 2. 创建并激活 Python 虚拟环境（可选）

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置 `.env` 文件

1. 在项目根目录创建 `.env` 文件
2. 添加你的 Google Gemini API Key：

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

3. 获取 API Key 的方式：
   - 访问 [Google AI Studio](https://makersuite.google.com/)
   - 创建 API Key（需 Google 账号）
   - 将生成的密钥复制到 `.env` 文件中

### 5. 启动 Streamlit

```bash
streamlit run app.py
```

### 6. 打开浏览器

访问 `http://localhost:8501`，输入问题即可获取答案。

---

## 🖼 示例界面

### 输入问题：

```text
请帮我计算 256 的阶乘。
```

### Agent 思考过程：

```json
[
  {
    "step": 1,
    "thought": "用户要求计算256的阶乘",
    "tool": "Python REPL",
    "input": "math.factorial(256)",
    "observation": "计算结果: 8.578e+506"
  }
]
```

### 最终答案：

```text
256! = 8.578e+506
```

---

## 📁 项目结构

```
ReActAgentWebDemo/
│
├─ agent.py        # 初始化 Agent、工具集成和记忆管理
├─ app.py          # Streamlit 网页界面和交互逻辑
├─ .env            # 存放 Google Gemini API Key（需用户自行创建）
├─ .gitignore      # 忽略 .env 等敏感文件
├─ requirements.txt
└─ README.md
```

---

## ⚠️ 重要提示

### 1. API Key 安全

- 不要将 `.env` 文件提交到版本控制
- 在 `.gitignore` 中添加 `.env` 条目
- 部署时使用环境变量而非硬编码

### 2. 环境配置

- 确保 Python 版本 ≥ 3.11
- 首次运行可能需要安装系统依赖：

```bash
# Ubuntu/Debian
sudo apt-get install python3-dev

# macOS
brew install python-tk
```

---

## ⚡ 可扩展性

- 可新增更多工具（如数据库查询、文件解析等）
- 可改写 prompt 模板，定制 Agent 行为
- 可部署到云服务器或 Docker 实现远程访问
- 可集成更多 LLM 模型（如 OpenAI, Claude 等）

---

## 🔗 参考

- [LangChain 官方文档](https://python.langchain.com/docs/get_started/introduction)
- [Google Gemini API 文档](https://ai.google.dev/)
- [Streamlit 官方文档](https://docs.streamlit.io/)
- [Python .env 配置最佳实践](https://python-dotenv.readthedocs.io/en/latest/)