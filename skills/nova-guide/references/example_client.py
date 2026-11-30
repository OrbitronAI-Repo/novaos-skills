"""Call one authorized A2A endpoint and read back the same task."""
import argparse
import asyncio
import json
from novaos_client_sdk import Client, Task, TaskState


async def call_and_read(url, skill, text):
    async with Client(base_url=url) as client:
        task = await client.send_message(text, skill_id=skill)
        if not isinstance(task, Task):
            raise RuntimeError("The endpoint did not return a task.")
    async with Client(base_url=url) as reader:
        saved = await reader.get_task(task.id)
    if saved.id != task.id:
        raise RuntimeError("The saved result belongs to a different task.")
    if saved.status.state != task.status.state:
        raise RuntimeError("The task changed state; follow its documented lifecycle.")
    return saved


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="Authorized endpoint supplied by the user")
    parser.add_argument("--skill", required=True)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    saved = await call_and_read(args.url, args.skill, args.input)
    print(json.dumps(saved.to_dict(), indent=2))
    return 0 if saved.status.state == TaskState.COMPLETED else 2


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
