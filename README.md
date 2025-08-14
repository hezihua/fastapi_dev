# FastAPI Development Project

一个使用FastAPI框架的现代化Web应用后端项目，集成了PostgreSQL和Redis。

## 技术栈

- FastAPI: 现代化的Python Web框架
- PostgreSQL: 主数据库
- Redis: 缓存和会话管理
- SQLAlchemy: ORM框架
- Alembic: 数据库迁移工具
- UV: Python包管理工具

## 项目结构

```
fastapi_dev/
├── app/
│   ├── api/        # API路由
│   ├── core/       # 核心配置
│   ├── db/         # 数据库配置
│   ├── models/     # 数据库模型
│   ├── schemas/    # Pydantic模型
│   ├── services/   # 业务逻辑
│   └── utils/      # 工具函数
├── tests/          # 测试文件
├── alembic/        # 数据库迁移
└── pyproject.toml  # 项目配置
```

## 开始使用

1. 克隆项目
```bash
git clone <repository-url>
cd fastapi_dev
```

2. 安装依赖
```bash
# 方式1: 使用 uv (推荐)
uv sync

# 方式2: 传统方式
uv venv
source .venv/bin/activate
uv pip install -e .

# 安装开发依赖
uv pip install -e .[dev]
```

3. 配置环境变量
```bash
cp .env.example .env
# 编辑.env文件，设置必要的环境变量
```

4. 运行数据库迁移
```bash
alembic upgrade head
```

5. 启动服务
```bash
uvicorn app.main:app --reload
```

## API文档

启动服务后，访问以下地址查看API文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 开发指南

- 遵循PEP 8编码规范
- 使用Ruff进行代码格式化和检查
- 所有新功能都需要编写测试
- 使用alembic进行数据库迁移管理 