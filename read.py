import sys
import time

import redis.exceptions
from redis.typing import ResponseT

from client import RedisManager

red = RedisManager()


def read_messages(consumer_name: str):
    while True:
        try:
            messages: ResponseT = red.client.xreadgroup(
                groupname="Navya_group",
                consumername=consumer_name,
                streams={"Navya": ">"},
                count=1,
                block=5000,
            )

            if not messages:
                # Optional: log idle
                # print(f"[{consumer_name}] Waiting for messages...")
                continue
            print("Raw messages:", messages)
            print("Type:", type(messages))
            # for stream, entries in messages:
            #     for msg_id, data in entries:
            #         print(f"[{consumer_name}] Processing: {msg_id} -> {data}")
            #         # Simulate work
            #         time.sleep(5)
            #         # Acknowledge after successful processing
            #         red.client.xack("Navya", "Navya_group", msg_id)
            for k, v in messages.items():
                ids = v[0][0][0]
                name = v[0][0][1]
                print(name)
                red.client.xack("Navya", "Navya_group", ids)
                time.sleep(10)

        except redis.exceptions.ConnectionError:
            print(f"[{consumer_name}] Redis connection lost. Retrying in 5s...")
            time.sleep(5)
        except KeyboardInterrupt:
            print(f"\n[{consumer_name}] Shutting down gracefully.")
            break
        except Exception as e:
            print(f"[{consumer_name}] Error: {e}")
            time.sleep(2)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python consumer.py <consumer_name>")
        sys.exit(1)

    consumer_name = sys.argv[1]
    read_messages(consumer_name)
