import asyncio
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from pymilvus import connections, utility


DB_URL = "postgresql+asyncpg://insurance:insurance123@192.168.150.101:5432/eduagent"

async def check_postgres():
    engine = create_async_engine(DB_URL)
    async with engine.connect() as conn:
        r = await conn.execute(text("SELECT 1"))
        print("✅ PostgreSQL 连通：", r.scalar())
    await engine.dispose()

def check_milvus():
    connections.connect(alias="default", host="192.168.150.101", port="19530")
    print("✅ Milvus 连通，已有集合：", utility.list_collections())

async def main():
    await check_postgres()
    check_milvus()

asyncio.run(main())
