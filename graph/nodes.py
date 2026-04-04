import json

from graph.states import StockState
from openai import OpenAI
from security.encryption import encrypt, decrypt
from config.settings import OPENAI_API_KEY, MODEL 

client = OpenAI(api_key=OPENAI_API_KEY)

def fetch_stock_name(state: StockState) -> dict:
    # user_prompt = f"""
    #     Consider the amount {state["budget"]}, and get list of stocks that can be bought within this budget.
    #     Return one stock name that is currently performing well in the market.

    #     Example output: AAPL
    #     Return nothing else — no explanation, no punctuation.
    # """

    # response = client.chat.completions.create(
    #     model=model,
    #     messages=[
    #         {"role": "user", "content": user_prompt},
    #         {"role": "system", "content": "You are an expert in stock market. You have complete knowledge of all the companies shares and their foundations."}
    #         ]
    # )

    return {"stock_name": "Reliance"}

    # return {"stock_name": response.choices[0].message.content.strip()}

def fetch_stock_price(state: StockState) -> dict:
    # user_prompt = f"""
    #     Consider the stock {state["stock_name"]}, and get the price of one share of this stock.
    #     Example output: 150.00
    #     Return nothing else — no explanation, no punctuation.
    # """

    # response = client.chat.completions.create(
    #     model=MODEL,
    #     messages=[
    #         {"role": "user", "content": user_prompt},
    #         {"role": "system", "content": "You are an expert financial advisor, specializing in stock market analysis. Understand the market trend and give the name of stock of which 1 share can be brought within mentioned budget"}
    #     ]
    # )

    return {"stock_price": 2500.00}

def get_human_input(state: StockState) -> None:
    print(f"USER INPUT: {decrypt(state['human_decision'])}")
    return {}

def perform_trade(state: StockState) -> dict:
    rec = json.loads(decrypt(state["recommendation"]))

    if decrypt(state["human_decision"]) == "APPROVED":
        print(f"EXECUTING trade for {decrypt(state['stock_name'])}")
        print(f"Action: {rec['action']}")
        print(f"Confidence: {rec['confidence']}%")
        print(f"Reasoning: {rec['reasoning']}")
        return {"trade_status": "EXECUTED"}
    
    return {"trade_status": encrypt("REJECTED")}


