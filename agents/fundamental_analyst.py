from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def create_fundamental_node(retriever):
    def fundamental_analysis(state) -> dict:
        results = retriever.retrieve(
            f"{state['stock_name']} revenue profit EBITDA financial results"
        )
        context = "\n\n".join([r["content"] for r in results])

        user_prompt = f"""
            Stock: {state['stock_name']}
            Current Price: {state['stock_price']}
            
            Use ONLY the following financial data from the actual annual report:
            {context}
            
            Analyse the valuation — is it overvalued or undervalued?
            Give a concise 2-3 line analysis only.
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": user_prompt},
                {"role": "system", "content": "You are a fundamental analysis expert specializing in valuation. Reason only from provided data."}
             ]
        )

        return {"fundamental_analysis": response.choices[0].message.content}
    return fundamental_analysis