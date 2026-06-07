import asyncio

from langchain_core.messages import HumanMessage

from agent.graph import graph


async def main():

    while True:

        user_input = input("> ")

        if user_input.lower() in ["exit", "quit"]:
            break

        response = await graph.ainvoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ]
        },
        config={
            "configurable": {
                "thread_id": "1"
            }
        }
    )

        print(response["messages"][-1].content)


asyncio.run(main())