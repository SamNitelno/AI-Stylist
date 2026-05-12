import json

from aiokafka import AIOKafkaConsumer
from app.core.settings import settings
from app.core.websocket import manager
from app.services.repository import complete


# async def start_try_on_consumer() -> None:
#     consumer = AIOKafkaConsumer(
#         "try-on.completed",
#         bootstrap_servers=settings.KAFKA_URL,
#         group_id="try-on",
#         value_deserializer=lambda v: json.loads(v.decode("utf-8")),
#     )
#     await consumer.start()

#     try:
#         async for message in consumer:
#             data = message.value
#             user_id = data.get("user_id")

#             await complete(data)
#             await manager.send_to_user(int(user_id), data)
#     finally:
#         await consumer.stop()
