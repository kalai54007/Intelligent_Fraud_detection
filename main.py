import json
from pathlib import Path
from typing import Annotated

import joblib
import pandas as pd
from fastapi import Body, FastAPI
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Intelligent Fraud Detection System")
folder = Path(__file__).resolve().parent / "model"
bundle = joblib.load(folder / "fraud_model.joblib")
model = bundle["pipeline"]
threshold = float(bundle["threshold"])


class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, strict=True)
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float = Field(ge=0)


examples = {
    label: {"summary": label, "value": json.loads((folder / filename).read_text())}
    for label, filename in [
        ("High risk", "example.json"),
        ("Low risk", "legitimate.json"),
    ]
}


@app.post("/predict")
def predict(transaction: Annotated[Transaction, Body(openapi_examples=examples)]):
    """Score one anonymized transaction. The score is not a calibrated probability."""
    row = pd.DataFrame([transaction.model_dump()], columns=bundle["features"])
    if bundle["method"] == "negative_score_samples":
        score = float(-model.score_samples(row)[0])
    else:
        score = float(model.predict_proba(row)[0, 1])
    return {
        "fraud_score": score,
        "threshold": threshold,
        "classification": "Potential fraud" if score >= threshold else "Legitimate",
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
