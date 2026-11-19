"""启动入口：显式使用 SelectorEventLoop（psycopg 异步不支持 Windows 默认的 ProactorEventLoop）"""
import asyncio
import selectors
import sys

import uvicorn

from main import app


async def _serve():
    config = uvicorn.Config(app, host="127.0.0.1", port=8001, loop="asyncio")
    server = uvicorn.Server(config)
    await server.serve()


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.run(
            _serve(),
            loop_factory=lambda: asyncio.SelectorEventLoop(selectors.SelectSelector()),
        )
    else:
        asyncio.run(_serve())
