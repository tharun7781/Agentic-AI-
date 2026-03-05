import asyncio
from workflow_graph import build_graph


async def main():

    graph = build_graph()

    question = input("Ask your database question: ")

    result = await graph.ainvoke({
        "question": question
    })

    print("\nWorkflow completed")

    print("PDF generated at:")

    print(result["pdf_path"])


if __name__ == "__main__":

    asyncio.run(main())