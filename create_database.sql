-- 创建数据库的SQL脚本

-- 1. 连接到PostgreSQL默认数据库（通常是postgres）
-- psql -U postgres

-- 2. 创建数据库
CREATE DATABASE fastapi_dev
    WITH 
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.utf8'
    LC_CTYPE = 'en_US.utf8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    TEMPLATE = template0;

-- 3. 添加注释
COMMENT ON DATABASE fastapi_dev IS 'FastAPI开发项目数据库';

-- 4. 创建应用用户（可选，用于安全考虑）
-- CREATE USER fastapi_user WITH PASSWORD 'your_password_here';

-- 5. 授权给应用用户（可选）
-- GRANT ALL PRIVILEGES ON DATABASE fastapi_dev TO fastapi_user;

-- 6. 连接到新创建的数据库
-- \c fastapi_dev

-- 7. 创建扩展（如果需要）
-- CREATE EXTENSION IF NOT EXISTS "uuid-ossp";  -- UUID生成扩展
-- CREATE EXTENSION IF NOT EXISTS "pgcrypto";   -- 加密扩展 