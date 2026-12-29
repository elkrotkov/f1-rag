"""Count what every Claude call costs, and stop before the budget is spent."""

import asyncio
from contextvars import ContextVar

from anthropic.resources.messages import AsyncMessages, Messages

PRICES = {  # dollars per million tokens: (input, output)
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-6": (2.00, 10.00),
}
PARALLEL = 5  # how many calls may run at the same time
RESERVE = 0.02  # dollars kept free for each call that is still running (a call costs less than that)

part = ContextVar("part")  # who is calling right now: "app", "ragas" or "judge"
spent = {"app": 0.0, "ragas": 0.0, "judge": 0.0}
calls = {"app": 0, "ragas": 0, "judge": 0}


class OverBudget(Exception):
    pass


def total():
    return sum(spent.values())


def track(budget):
    """Wrap the SDK's create() methods, so the app, RAGAS and the judge are all counted."""
    create, acreate = Messages.create, AsyncMessages.create
    running = 0
    queue = asyncio.Semaphore(PARALLEL)

    def start():
        nonlocal running
        if total() + RESERVE * (running + 1) > budget:
            raise OverBudget(f"stopped at ${total():.3f}, the limit is ${budget:.2f}")
        running += 1

    def finish(request, response):
        price_in, price_out = PRICES[request["model"]]
        usage = response.usage
        spent[part.get()] += (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1e6
        calls[part.get()] += 1

    def counted(self, **request):
        nonlocal running
        start()
        try:
            response = create(self, **request)
            finish(request, response)
            return response
        finally:
            running -= 1

    async def acounted(self, **request):
        nonlocal running
        async with queue:
            start()
            try:
                response = await acreate(self, **request)
                finish(request, response)
                return response
            finally:
                running -= 1

    Messages.create, AsyncMessages.create = counted, acounted


def report():
    parts = ", ".join(f"{p} ${spent[p]:.4f} ({calls[p]} calls)" for p in spent)
    return f"${total():.4f}: {parts}"
