from openai import OpenAI
from pydantic import BaseModel, field_validator
from typing import Literal
from config.settings import OPENAI_API_KEY, MODEL
import json

client = OpenAI(api_key=OPENAI_API_KEY)

# Pydantic model — validates LLM output structure
class Recommendation(BaseModel):
    action: Literal["BUY", "HOLD", "SELL"]
    reasoning: str
    confidence: int

    @field_validator("confidence")
    def confidence_must_be_valid(cls, v):
        if not 0 <= v <= 100:
            raise ValueError("Confidence must be between 0 and 100")
        return v

def create_recommendation_node(retriever):
    def recommendation_analysis(state) -> dict:
        user_prompt = f"""
            Fundamental Analysis: {state['fundamental_analysis']}
            Sentiment Analysis: {state['sentimental_analysis']}
            
            Return ONLY a valid JSON object with exactly these fields:
            {{
                "action": "BUY" or "HOLD" or "SELL",
                "reasoning": "one line reasoning",
                "confidence": a number between 0 and 100
            }}
            
            Rules:
            - action must be exactly one of: BUY, HOLD, SELL
            - No markdown, no code fences, no explanation
            - Return raw JSON only
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": user_prompt},
                {"role": "system", "content": "You are a stock market advisor. Give concise and precise recommendations strictly in the required JSON format."}
            ],
            response_format={"type": "json_object"}  # forces valid JSON
        )

        # parse and validate
        raw = json.loads(response.choices[0].message.content)
        recommendation = Recommendation(**raw)  # validates structure + values

        return {"recommendation": recommendation.model_dump()}
    return recommendation_analysis