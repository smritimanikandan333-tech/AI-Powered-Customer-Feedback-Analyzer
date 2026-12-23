from pydantic import BaseModel, Field, ValidationError
from typing import Literal

class FeedbackAnalysis(BaseModel):
    sentiment: Literal["Positive", "Negative", "Neutral"]
    topic: str = Field(min_length=2)
    satisfaction: Literal["High", "Medium", "Low"]
    recommendation: str = Field(min_length=5)

def generate_response(attempt):
    if attempt == 1:
        return {
            "sentiment": "Good",
            "topic": "Delivery",
            "satisfaction": "High",
            "recommendation": "Maintain quality"
        }
    return {
        "sentiment": "Positive",
        "topic": "Fast delivery",
        "satisfaction": "High",
        "recommendation": "Maintain delivery quality"
    }

def analyze_feedback():
    for attempt in range(1, 4):
        try:
            data = generate_response(attempt)
            result = FeedbackAnalysis.model_validate(data)
            print(f"Valid output on attempt {attempt}")
            return result
        except ValidationError:
            print(f"Attempt {attempt} failed validation")

    raise ValueError("Maximum retries reached")

if __name__ == "__main__":
    result = analyze_feedback()
    print("\nFINAL JSON OUTPUT:")
    print(result.model_dump_json(indent=4))
