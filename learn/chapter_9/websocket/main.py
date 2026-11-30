import asyncio
from typing import Any

from starlette.applications import Starlette
from starlette.endpoints import WebSocketEndpoint
from starlette.routing import WebSocketRoute
from starlette.websockets import WebSocket


class UserCount(WebSocketEndpoint):
    encoding = 'text'
    sockets = []

    # When a client connects, add it to the list
    # of sockets and notify other users of new count
    async def on_connect(self, websocket):
        await websocket.accept()
        self.sockets.append(websocket)
        await self._send_count()

    # When a client disconnects, remove it from the list of
    # sockets and notify other users of the new count.
    async def on_disconnect(self, websocket: WebSocket, close_code: int) -> None:
        UserCount.sockets.remove(websocket)
        await self._send_count()

    async def on_receive(self, websocket: WebSocket, data: Any) -> None:
        pass

    # Notify other users how many users are connected. If there is an exception while
    # sending, remove them from the list.
    async def _send_count(self):
        if len(UserCount.sockets) > 0:
            count_str = str(len(UserCount.sockets))

            task_to_socket = {
                asyncio.create_task(websocket.send_text(count_str)) : websocket
                for websocket in self.sockets
            }

            done, pending = await asyncio.wait(task_to_socket)

            for task in done:
                if task.exception() is not None:
                    if task_to_socket[task] in self.sockets:
                        self.sockets.remove(task_to_socket[task])

app = Starlette(routes=[WebSocketRoute('/counter', UserCount)])