"""Homework 5: an A2A server, so that other agents can ask our agents about Formula 1.

A2A (Agent2Agent) is a protocol: a set of rules for how agents find each other and talk over HTTP.
This file is only a thin layer. All the thinking happens in agents.py.

Run:  python a2a_server.py      (stop it with Ctrl+C)
Then: python a2a_client.py "my question"      in a second terminal
"""

import asyncio
import logging
import socket
import sys
import threading

import agents  # keep this import first: it imports torch before faiss
import uvicorn
from a2a.helpers import new_task, new_text_message, new_text_part
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandlerV2
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore, TaskUpdater
from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill, TaskState
from a2a.types import TaskNotCancelableError
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.trustedhost import TrustedHostMiddleware

HOST = "127.0.0.1"  # only this computer. There is no login, so never open the server to the internet.
PORT = 9999
MAX_LENGTH = 2000  # characters in a question

# The Agent Card is like a business card: other agents read it to learn what we can do.
# The SDK shows it at http://127.0.0.1:9999/.well-known/agent-card.json
CARD = AgentCard(
    name="F1 assistant",
    description="Answers questions about Formula 1, with links to its sources. It checks each answer "
    "before sending it, and says so if it doesn't have enough data. It doesn't answer questions about "
    "other topics. Every question is separate: it doesn't remember earlier ones.",
    version="1.0.0",
    supported_interfaces=[
        AgentInterface(url=f"http://{HOST}:{PORT}/", protocol_binding="JSONRPC", protocol_version="1.0")
    ],
    capabilities=AgentCapabilities(streaming=False, push_notifications=False),
    default_input_modes=["text/plain"],
    default_output_modes=["text/plain"],
    skills=[
        AgentSkill(
            id="answer-f1-questions",
            name="Answer Formula 1 questions",
            description="Send one question as text, in any language. You get a text answer with sources.",
            tags=["formula 1", "question answering"],
            examples=[
                "Who won in Monaco in 2024?",
                "Which tyres did Hamilton use in Singapore in 2025?",
                "Who was the champion in 2021?",
            ],
        )
    ],
)

graph = agents.build_graph()
one_at_a_time = threading.Lock()  # the search models must not work on two questions at once


def run_agents(question: str) -> str:
    """Send one question through the four agents. A second question waits here for the first one."""
    with one_at_a_time:
        return agents.format_answer(graph.invoke({"question": question}))


class F1Executor(AgentExecutor):
    """The SDK calls execute() for every message. In A2A, each piece of work is called a task."""

    async def execute(self, context, event_queue):
        question = context.get_user_input().strip()
        await event_queue.enqueue_event(
            new_task(context.task_id, context.context_id, TaskState.TASK_STATE_SUBMITTED)
        )
        task = TaskUpdater(event_queue, context.task_id, context.context_id)

        # Check the question before any LLM call, because calls cost money.
        if not question:
            return await task.reject(new_text_message("The question is empty. Send it as text."))
        if len(question) > MAX_LENGTH:
            return await task.reject(
                new_text_message(f"The question is too long. The limit is {MAX_LENGTH} characters.")
            )

        await task.start_work()
        try:
            # The agents are slow. In their own thread, they don't stop the server from answering others.
            answer = await asyncio.to_thread(run_agents, question)
        except agents.ask.AskError as e:  # a known problem with a short message, such as no credit
            return await task.failed(new_text_message(str(e)))
        except Exception:  # anything else: the details go only to this terminal, never to the other agent
            logging.exception("Unexpected problem")
            return await task.failed(new_text_message("Something went wrong inside the F1 assistant."))
        # A refusal and "not enough data" are normal answers too, so the task is completed.
        await task.add_artifact([new_text_part(answer)], name="answer")
        await task.complete()

    async def cancel(self, context, event_queue):
        raise TaskNotCancelableError("A running question can't be stopped.")


def build_app():
    """The web app with two addresses: the Agent Card and the one that takes questions."""
    handler = DefaultRequestHandlerV2(F1Executor(), InMemoryTaskStore(), CARD)
    return Starlette(
        routes=create_agent_card_routes(CARD) + create_jsonrpc_routes(handler, rpc_url="/"),
        # Refuse requests that reach us under another name, such as a trick from a website.
        middleware=[Middleware(TrustedHostMiddleware, allowed_hosts=[HOST, "localhost"])],
    )


def main():
    try:
        listener = socket.create_server((HOST, PORT))
    except OSError as e:
        sys.exit(f"Can't use port {PORT}. Is the server already running? ({e.strerror})")
    print(f"The F1 assistant is ready at http://{HOST}:{PORT}. Stop it with Ctrl+C.")
    try:
        uvicorn.Server(uvicorn.Config(build_app(), log_level="warning")).run(sockets=[listener])
    except KeyboardInterrupt:  # Ctrl+C is the normal way to stop
        print("Stopped.")


if __name__ == "__main__":
    main()
