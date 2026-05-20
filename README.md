# Travel Agent

一个基于 DeepSeek、Tavily、wttr.in 的旅行助手示例项目。用户输入旅行需求后，后端会调用大语言模型规划步骤，并按需使用天气查询和景点搜索工具，前端展示最终回答和执行过程。

## 功能

- 查询指定城市实时天气
- 根据城市和天气推荐旅游景点
- FastAPI 后端接口
- 原生 HTML/CSS/JavaScript 前端
- 支持 `.env` 本地配置 API Key

## 项目结构

```text
.
├── frontend/                  # 前端页面
├── src/
│   ├── api.py                 # FastAPI 入口
│   ├── agent_runner.py        # Agent 主循环
│   ├── llm_client.py          # OpenAI 兼容 LLM 客户端
│   ├── main_loop.py           # 命令行入口
│   ├── prompts/               # Prompt 文件
│   └── tool/                  # 工具函数
├── test/                      # 手动/测试脚本
├── requirements.txt
└── README.md
```

## 环境准备

创建并激活虚拟环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

安装依赖：

```bash
python -m pip install -r requirements.txt
```

在项目根目录创建 `.env`：

```env
DEEPSEEK_API_KEY=你的DeepSeekKey
TAVILY_API_KEY=你的TavilyKey
```

`.env` 已加入 `.gitignore`，不要上传真实 Key。

## 启动 Web 应用

```bash
python -m uvicorn src.api:app --host 127.0.0.1 --port 8000
```

浏览器打开：

```text
http://127.0.0.1:8000
```

## 命令行运行

```bash
python -m src.main_loop
```

## 测试

运行天气测试：

```bash
python -m pytest -s test/tool/test_get_weather.py
```

运行景点测试：

```bash
python -m pytest -s test/tool/test_get_attraction.py
```

## GitHub 上传注意

不要上传以下内容：

- `.env`
- `.venv/`
- `__pycache__/`
- `.pytest_cache/`
- `.idea/`
- 本地学习资料 `Hello-Agents.pdf`
