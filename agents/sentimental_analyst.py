from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def create_sentiment_node(retriever):
    def sentimental_analysis(state) -> dict:
        results = retriever.retrieve(
            f"{state['stock_name']} revenue profit EBITDA financial results"
        )
        context = "\n\n".join([r["content"] for r in results])

        user_prompt = f"""
            Stock: {state['stock_name']}
            Current Price: {state['stock_price']}
            
            Use ONLY the following financial data from the actual annual report:
            {context}
            
            Analyse the sentiment of the market towards this stock based on recent news and social media trends. 
            Is the sentiment positive, negative, or neutral? Give a concise 2-3 line analysis only.
            Give a concise 2-3 line analysis only.
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": user_prompt},
                {"role": "system", "content": "You are a sentimental analysis expert specializing in market sentiment. Reason only from provided data."}
            ]
        )

        return {"sentimental_analysis": response.choices[0].message.content}
    return sentimental_analysis