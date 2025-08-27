from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI()

class Record(BaseModel):
    id: int
    name: str
    category: str
    sub_category: str

def format_records(records: List[Dict[str, Any]]) -> Dict[str, Dict[str, List[Dict[str, Any]]]]:
    result = {}
    for r in records:
        cat = r["category"]
        sub = r["sub_category"]

        if cat not in result:
            result[cat] = {}
        if sub not in result[cat]:
            result[cat][sub] = []

        result[cat][sub].append({
            "id": r["id"],
            "name": r["name"]
        })
    return result


@app.post("/process")
def format_endpoint(records: List[Record]):
    data = [r.dict() for r in records]
    return format_records(data)
