import os

import redis
from dotenv import load_dotenv
from redis import ConnectionPool, Redis

load_dotenv()


class RedisManager:
    def __init__(self):
        host = os.getenv("REDIS_HOST", "localhost")
        port = int(os.getenv("REDIS_PORT", 6379))

        pool = ConnectionPool(
            host=host,
            port=port,
            decode_responses=True,
            max_connections=20,
            protocol=3,
        )
        self.client = Redis(connection_pool=pool)

    def add_messages(self, data: dict, *, name_key: str):
        self.client.hset(name_key, mapping=data)
        names = [key for key in self.client.scan_iter()]
        return names

    def streams(self, data: dict, *, stream_name: str = "Navya") -> None:
        str_data = {k: str(v) for k, v in data.items()}
        self.client.xadd(stream_name, str_data)

    def create_group(
        self, group_name: str = "Navya_group", stream_name: str = "Navya"
    ) -> None:
        try:
            self.client.xgroup_create(stream_name, group_name, id="0", mkstream=True)
        except redis.exceptions.ResponseError as e:
            if "BUSYGROUP" in str(e):
                print(f"[INFO] Consumer group '{group_name}' already exists.")
            else:
                raise


if __name__ == "__main__":
    red = RedisManager()

    for i in range(2000):
        red.streams(data={"name": f"test_{i}"}, stream_name="Navya")

    red.create_group("Navya_group", "Navya")
