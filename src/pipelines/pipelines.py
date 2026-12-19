from langchain_core.messages import HumanMessage
from rich import print as pt

from src.agents.agents import (
    build_reader_agent,
    build_search_agent,
    critic_chain,
    writer_chain,
)


def run_reasearch_pipeline(topic: str) -> dict:

    state = {}

    # search agent working
    print("\n" + "= " * 50)
    print("step 1 - search agent is working ...")
    print("=" * 50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content=f"Find recent, reliable and detailed information about: {topic}"
                )
            ]
        }
    )

    state["search_results"] = search_result["messages"][-1].content

    pt("\n search result ", state["search_results"])

    # reader agent working
    print("\n" + "= " * 50)
    print("step 2 - reader agent is working ...")
    print("=" * 50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke(
        {
            "messages" : [
                HumanMessage(
                    content=f"Based on the following search results about '{topic},"
                    f"pick the most relevant URL and scrape it for deeper content. \n\n"
                    f"Search results: \n{state['search_results'][:800]}"
                )
            ]
        }
    )

    state['scraped_content'] = reader_result['messages'][-1].content

    pt("\nscraped content: \n", state["scraped_content"])


    # writer agent working
    print("\n" + "= " * 50)
    print("step 3 - writer agent is working ...")
    print("=" * 50)


    research_combined = (
        f"SEARCH RESULTS: \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT: \n {state['scraped_content']}"
    )

    state['report'] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })


    pt("\n Final report \n", state['report'])


    # critc agent working
    print("\n" + "= " * 50)
    print("step 4 - critc agent is working ...")
    print("=" * 50)

    state['feedback'] = critic_chain.invoke({
        "report":state['report']
    })

    pt("\n Critic report \n", state['feedback'])

    return state
