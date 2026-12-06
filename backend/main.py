# backend/main.py
# 启动：uvicorn backend.main:app --reload --port 8000
#
# 装配四步（对照讲义 8.6）：
#   ① lifespan   启动钩子：日志 → DB 迁移 → 本地模型预热 → MCP lifespan
#   ② FastAPI    创建应用，挂 lifespan 与文档地址
#   ③ CORS       放行前端开发端口
#   ④ 挂载       include_router(api_router, /api/v1) + mount 两个 MCP 子应用 + /health
import os
import sys

# Windows conda 专用：把 base 环境的 Library/bin 加入 DLL 搜索路径，
# 让 _lzma.pyd 能找到 liblzma.dll（非 Windows 跳过，不影响 Linux/Mac）
if sys.platform == "win32":
    _conda_base_lib_bin = os.path.normpath(
        os.path.join(os.path.dirname(sys.executable), "..", "..", "Library", "bin")
    )
    if os.path.isdir(_conda_base_lib_bin):
        os.add_dll_directory(_conda_base_lib_bin)

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import get_settings                                    # 配置（第 3 章）
from backend.core.logger import configure_logging, get_logger              # 日志（3.3）
from backend.api.router import api_router                                  # 8.6.1 聚合的总路由

settings = get_settings()

# MCP 子应用在 lifespan 定义前创建，保证 lifespan 与 mount 用的是同一个实例
from backend.mcp.knowledge_base_server import mcp as kb_mcp                # 知识库 MCP（5.11）
from backend.mcp.web_search_server import mcp as ws_mcp                    # 联网搜索 MCP（5.11）

_kb_app = kb_mcp.streamable_http_app()
_ws_app = ws_mcp.streamable_http_app()


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    logger = get_logger(__name__)
    logger.info("app.starting | env=%s port=%s", settings.app_env, settings.app_port)

    # ① DB Schema 自动迁移（幂等）—— 失败只告警，不拦启动
    try:
        from backend.db.migrations import run_migrations
        await run_migrations()
    except Exception as e:
        logger.warning("app.migrations_failed | error=%s", e)

    # ② 并行预热三个本地模型（各自丢线程池，避免阻塞事件循环）
    try:
        from backend.core.reranker import BGEReranker                    # 重排序（5.8）
        from backend.core.query_classifier import QueryClassifier         # 意图分类（5.9）
        from backend.core.knowledge_base import BGEMEmbedder              # BGE-M3 嵌入（5.4）

        loop = asyncio.get_running_loop()
        await asyncio.gather(
            loop.run_in_executor(None, BGEReranker.get_instance),
            loop.run_in_executor(None, QueryClassifier.get_instance),
            loop.run_in_executor(None, BGEMEmbedder.get_instance),
        )
        logger.info("app.local_models_warmed_up")
    except Exception as e:
        logger.warning("app.local_models_warmup_failed | error=%s", e)

    # ③ 驱动两个 MCP 子应用的生命周期（mount 不会自动调用）
    async with _kb_app.router.lifespan_context(_kb_app):
        async with _ws_app.router.lifespan_context(_ws_app):
            logger.info("app.started")
            yield

            # ── 关闭时 ──
            logger.info("app.shutting_down")
            try:
                from backend.core.llm_factory import LLMFactory
                LLMFactory.clear_cache()
            except Exception as e:
                logger.warning("app.shutdown_cleanup_failed | error=%s", e)
            logger.info("app.shutdown_complete")


app = FastAPI(
    title="EduAgent API",
    description="AI 助教智能体系统 API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS：放行前端开发端口（讲义原文 3000/5173/8080 + 本机实际使用的 3101）
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", "http://localhost:3101",
        "http://localhost:5173", "http://localhost:8080",
        "http://127.0.0.1:3000", "http://127.0.0.1:3101",
        "http://127.0.0.1:5173", "http://127.0.0.1:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")                          # 六业务全部落在 /api/v1/*

app.mount("/mcp/kb", _kb_app)
app.mount("/mcp/web-search", _ws_app)


@app.get("/health", tags=["系统"])
async def health_check():
    return {"status": "ok", "env": settings.app_env}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.main:app", host=settings.app_host, port=settings.app_port, reload=True)
