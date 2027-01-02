"""Homework 5: a small stand-in for "another agent" that asks our F1 agents over A2A.

It knows only the address of the server. It doesn't import agents.py or ask.py, so everything it gets
comes through the protocol.

Run:  python a2a_client.py "my question"      (a2a_server.py must be running in another terminal)
"""

import asyncio
import sys

import httpx
from a2a.client import A2ACardResolver, A2AClientError, ClientCallContext, create_client
from a2a.helpers import get_artifact_text, get_message_text, new_text_message
from a2a.types import Role, SendMessageRequest, TaskState

SERVER = "http://127.0.0.1:9999"
TIMEOUT = 300  # seconds: the first question also loads the search models, and questions wait in line


async def ask_agent(question: str) -> bool:
    """Read the Agent Card, send the question and print the reply. Returns True if it was answered."""
    # Step 1: the card tells us who this agent is, what it can do and where to send messages.
    async with httpx.AsyncClient() as http:
        card = await A2ACardResolver(http, SERVER).get_agent_card()
    print(f"Agent: {card.name}")
    for skill in card.skills:
        print(f"Skill: {skill.name}")

    # Step 2: send the question. The reply is a task with its state and, if all went well, the answer.
    message = new_text_message(question, role=Role.ROLE_USER)
    async with await create_client(card) as client:
        replies = client.send_message(
            SendMessageRequest(message=message), context=ClientCallContext(timeout=TIMEOUT)
        )
        async for reply in replies:
            task = reply.task
    print(f"Task:  {TaskState.Name(task.status.state)}\n")
    for artifact in task.artifacts:
        print(get_artifact_text(artifact))
    if task.status.HasField("message"):  # why the question was rejected or failed
        print(get_message_text(task.status.message))
    return task.status.state == TaskState.TASK_STATE_COMPLETED


def main():
    if len(sys.argv) != 2:
        sys.exit('Usage: python a2a_client.py "my question"')
    try:
        answered = asyncio.run(ask_agent(sys.argv[1]))
    except A2AClientError as e:
        sys.exit(f"Could not talk to the agent at {SERVER}. Is a2a_server.py running?\n{e}")
    sys.exit(0 if answered else 1)


if __name__ == "__main__":
    main()
