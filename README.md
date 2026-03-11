# miniClaw

AI 桌面助手，基于 Agent、Tool Call、Memory 实现，支持网页部署。

## 技术栈

- **AI 模型**: MiniMax-2.5
- **Agent 框架**: LangChain
- **后端**: FastAPI
- **前端**: React + TypeScript + Vite
- **存储**: SQLite

## 项目结构

```
miniClaw/
├── .env                    # 环境变量配置
├── .env.example            # 环境变量模板
├── requirements.txt        # Python 依赖
├── README.md               # 项目说明
├── backend/
│   ├── __init__.py
│   ├── agent/              # Agent 核心模块
│   │   ├── __init__.py
│   │   ├── agent.py        # Agent 主类
│   │   ├── config.py       # 配置文件
│   │   └── prompts.py      # 提示词模板
│   ├── tools/              # 工具集
│   │   ├── __init__.py
│   │   ├── bash_tool.py    # Bash 命令执行
│   │   ├── file_tool.py    # 文件读取
│   │   ├── http_tool.py    # HTTP 请求
│   │   └── search_tool.py  # 网络搜索
│   ├── memory/             # 记忆系统
│   │   ├── __init__.py
│   │   ├── chat_memory.py  # SQLite 存储
│   │   └── memory_manager.py
│   └── api/                # FastAPI 后端
│       ├── __init__.py
│       ├── main.py
│       ├── routes.py
│       └── schemas.py
└── frontend/               # React 前端
    ├── index.html
    ├── package.json
    ├── tsconfig.json
    ├── tsconfig.node.json
    ├── vite.config.ts
    └── src/
        ├── main.tsx
        ├── App.tsx
        ├── index.css
        ├── vite-env.d.ts
        ├── components/
        │   ├── ChatWindow.tsx
        │   ├── MessageInput.tsx
        │   └── Sidebar.tsx
        └── context/
            └── ChatContext.tsx
```

## 启动方式

### 1. 配置环境变量

复制并编辑 `.env` 文件，设置 MiniMax API Key：

```bash
cp .env.example .env
```

然后编辑 `.env` 文件：

```bash
MINIMAX_API_KEY=your_api_key_here
```

其他可选配置：

- `MINIMAX_BASE_URL`: API 地址 (默认: https://api.minimax.chat/v1)
- `MINIMAX_MODEL`: 模型名称 (默认: MiniMax-Text-01)
- `DATABASE_URL`: 数据库路径 (默认: sqlite:///./miniClaw.db)
- `PORT`: 服务端口 (默认: 8000)

### 2. 安装依赖

**Python 依赖：**

```bash
pip install -r requirements.txt
```

**前端依赖：**

```bash
cd frontend
npm install
```

### 3. 启动服务

**后端：**

```bash
python -m uvicorn backend.api.main:app --reload
```

**前端：**

```bash
cd frontend
npm run dev
```

### 4. 访问

打开浏览器访问 http://localhost:5173

## API 端点

- `GET /` - 根路径
- `POST /api/chat` - 发送消息
- `GET /api/history/{session_id}` - 获取历史记录
- `POST /api/clear` - 清除历史记录
- `GET /api/health` - 健康检查

## 功能特性

- **Agent**: 基于 LangChain LCEL 实现，支持工具调用
- **Tools**:
  - `bash`: 执行终端命令
  - `file_read`: 读取文件内容
  - `file_list`: 列出目录文件
  - `search`: 网络搜索
  - `fetch`: 获取网页内容
  - `http_request`: HTTP 请求
- **Memory**: SQLite 持久化对话历史
- **Frontend**: 响应式聊天界面

## 环境要求

- Python 3.10+
- Node.js 18+
- MiniMax API Key
