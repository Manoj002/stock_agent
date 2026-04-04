from rag.setup import setup_rag
from rag.retriever import HybridRetriever
from graph.graph import build_graph
from security.validation import TradeInput, HumanDecisionInput
from security.encryption import decrypt, encrypt
from langgraph.checkpoint.sqlite import SqliteSaver
from config.settings import THREAD_ID, CHECKPOINT_DB
from pydantic import ValidationError

def main():
    # 1. setup RAG
    collection = setup_rag()
    retriever = HybridRetriever(collection)

    # 2. validate inputs
    try:
        trade_input = TradeInput(budget=100.0)
        human_input = HumanDecisionInput(human_decision="APPROVED")
    except ValidationError as e:
        print(f"Validation error: {e}")
        return

    run_config = {"configurable": {"thread_id": THREAD_ID}}

    # 3. run graph
    with SqliteSaver.from_conn_string(CHECKPOINT_DB) as checkpointer:
        app = build_graph(retriever, checkpointer)

        app.invoke({"budget": encrypt(str(trade_input.budget))}, run_config)
        app.update_state(run_config, {"human_decision": encrypt(human_input.human_decision)})
        result = app.invoke(None, run_config)
        print("=== Final Result ===")
        print(f"Stock:          {result['stock_name']}")
        print(f"Price:          {result['stock_price']}")
        print(f"Budget:         {decrypt(result['budget'])}")
        print(f"Recommendation: {result['recommendation']}")
        print(f"Fundamental:    {result['fundamental_analysis']}")
        print(f"Sentiment:      {result['sentimental_analysis']}")
        print(f"Trade Status:   {result['trade_status']}") 

if __name__ == "__main__":
    main()