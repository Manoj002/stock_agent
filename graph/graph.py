from langgraph.graph import StateGraph, END
from langgraph.types import RetryPolicy
from langgraph.checkpoint.sqlite import SqliteSaver
from pydantic import ValidationError
from cryptography.fernet import Fernet

from graph.nodes import (
    fetch_stock_name,
    fetch_stock_price,
    get_human_input,
    perform_trade
)
from rag.retriever import HybridRetriever
from security.encryption import encrypt
from security.validation import HumanDecisionInput, TradeInput
from graph.states import StockState
from agents.fundamental_analyst import create_fundamental_node
from agents.sentimental_analyst import create_sentiment_node
from agents.recommendation_analyst import create_recommendation_node


retry_policy = RetryPolicy(
    max_attempts=3,
    retry_on=Exception  # retry on ANY exception
)

# try:
#     trade_input = TradeInput(budget=100.0)
# except ValidationError as e:
#     print(f"Input validation error: {e}")
#     exit()

# try:
#     human_input = HumanDecisionInput(human_decision="APPROVED")
# except ValidationError as e:
#     print(f"Human decision input validation error: {e}")
#     exit()

def build_graph(retriever, checkpointer):

    graph = StateGraph(StockState)

    graph.set_entry_point("fetch_stock_name")
    graph.add_node("fetch_stock_name", fetch_stock_name)
    graph.add_node("fetch_stock_price", fetch_stock_price)
    graph.add_node("fundamental_analysis", create_fundamental_node(retriever))
    graph.add_node("sentimental_analysis", create_sentiment_node(retriever))
    graph.add_node("get_recommendation", create_recommendation_node(retriever), retry=retry_policy)
    graph.add_node("get_human_input", get_human_input)
    graph.add_node("perform_trade", perform_trade)

    graph.add_edge("fetch_stock_name", "fetch_stock_price")
    graph.add_edge("fetch_stock_price", "fundamental_analysis")
    graph.add_edge("fetch_stock_price", "sentimental_analysis")
    graph.add_edge("fundamental_analysis", "get_recommendation")
    graph.add_edge("sentimental_analysis", "get_recommendation")
    graph.add_edge("get_recommendation", "get_human_input")
    graph.add_edge("get_human_input", "perform_trade")
    graph.add_edge("perform_trade", END)

    # ... add nodes, edges ...
    return graph.compile(
        checkpointer=checkpointer,
        interrupt_before=["get_human_input"]
    )

# with SqliteSaver.from_conn_string("checkpoints.db") as checkpoint_saver:
#     checkpoint_saver.setup()
    
#     app =  graph.compile(
#         checkpointer=checkpoint_saver,
#         interrupt_before=["get_human_input"]
#     )

#     app.invoke({ "budget": encrypt(str(trade_input.budget)) }, config)

#     app.update_state(config, { "human_decision": encrypt(human_input.human_decision) })

#     result = app.invoke(None, config)