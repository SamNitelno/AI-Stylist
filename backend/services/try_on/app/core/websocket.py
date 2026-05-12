from collections import defaultdict
from uuid import UUID

from fastapi import WebSocket, WebSocketDisconnect


class Manager:
    def __init__(self):
        self.active_connections: dict[UUID, list[WebSocket]] = defaultdict(
            list
        )

    async def connect(self, websocket: WebSocket, user_id: UUID):
        await websocket.accept()
        self.active_connections[user_id].append(websocket)

    async def disconnect(self, websocket: WebSocket, user_id: UUID):
        self.active_connections[user_id].remove(websocket)

        if not self.active_connections[user_id]:
            del self.active_connections[user_id]

    async def send_to_user(self, user_id: UUID, data: dict):
        if user_id in self.active_connections:
            for connection in self.active_connections[user_id]:
                try:
                    await connection.send_json(data)
                except WebSocketDisconnect:
                    pass


manager = Manager()
