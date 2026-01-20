from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI()

QUESTION_MAPPING = {
    "F101": {"weight": 0.045, "type": "scale", "invert_match": False},
    "F102": {
        "weight": 0.060,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.5, "C": 0.0},
            "B": {"A": 0.5, "B": 1.0, "C": 0.5},
            "C": {"A": 0.0, "B": 0.5, "C": 1.0},
        },
    },
    "F103": {"weight": 0.045, "type": "scale", "invert_match": False},
    "F104": {
        "weight": 0.060,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.0, "C": 0.5},
            "B": {"A": 0.0, "B": 1.0, "C": 0.5},
            "C": {"A": 0.5, "B": 0.5, "C": 1.0},
        },
    },
    "F105": {"weight": 0.030, "type": "scale", "invert_match": False},
    "F106": {"weight": 0.030, "type": "scale", "invert_match": False},
    "F107": {"weight": 0.030, "type": "scale", "invert_match": False},
    "C201": {"weight": 0.050, "type": "scale", "invert_match": False},
    "C202": {
        "weight": 0.075,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.25, "C": 0.5},
            "B": {"A": 0.25, "B": 1.0, "C": 0.25},
            "C": {"A": 0.5, "B": 0.25, "C": 1.0},
        },
    },
    "C203": {"weight": 0.0375, "type": "scale", "invert_match": False},
    "C204": {"weight": 0.025, "type": "scale", "invert_match": False},
    "C205": {"weight": 0.0625, "type": "scale", "invert_match": False},
    "P301": {"weight": 0.005, "type": "scale", "invert_match": False},
    "P302": {"weight": 0.006, "type": "scale", "invert_match": True},
    "P303": {"weight": 0.003, "type": "scale", "invert_match": False},
    "P304": {"weight": 0.002, "type": "scale", "invert_match": False},
    "P305": {"weight": 0.002, "type": "scale", "invert_match": False},
    "P306": {"weight": 0.002, "type": "scale", "invert_match": False},
    "A401": {
        "weight": 0.0175,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.5, "C": 0.0},
            "B": {"A": 0.5, "B": 1.0, "C": 0.5},
            "C": {"A": 0.0, "B": 0.5, "C": 1.0},
        },
    },
    "A402": {"weight": 0.010, "type": "free_text"},
    "A403": {"weight": 0.010, "type": "scale", "invert_match": False},
    "A404": {"weight": 0.0125, "type": "scale", "invert_match": False},
    "S501": {"weight": 0.050, "type": "scale", "invert_match": False},
    "S502": {"weight": 0.050, "type": "scale", "invert_match": False},
    "S503": {"weight": 0.020, "type": "scale", "invert_match": False},
    "S504": {"weight": 0.030, "type": "scale", "invert_match": False},
    "S505": {"weight": 0.020, "type": "scale", "invert_match": False},
    "S506": {"weight": 0.030, "type": "scale", "invert_match": False},
    "I601": {
        "weight": 0.020,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.75, "C": 0.25, "D": 0.0},
            "B": {"A": 0.75, "B": 1.0, "C": 0.5, "D": 0.25},
            "C": {"A": 0.25, "B": 0.5, "C": 1.0, "D": 0.75},
            "D": {"A": 0.0, "B": 0.25, "C": 0.75, "D": 1.0},
        },
    },
    "I602": {"weight": 0.005, "type": "scale", "invert_match": False},
    "I603": {"weight": 0.010, "type": "scale", "invert_match": False},
    "I604": {
        "weight": 0.030,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.5, "C": 0.2, "D": 0.5, "E": 0.2},
            "B": {"A": 0.5, "B": 1.0, "C": 0.2, "D": 0.5, "E": 0.2},
            "C": {"A": 0.2, "B": 0.2, "C": 1.0, "D": 0.0, "E": 0.2},
            "D": {"A": 0.5, "B": 0.5, "C": 0.0, "D": 1.0, "E": 0.2},
            "E": {"A": 0.2, "B": 0.2, "C": 0.2, "D": 0.2, "E": 1.0},
        },
    },
    "I605": {"weight": 0.015, "type": "scale", "invert_match": False},
    "I606": {
        "weight": 0.015,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.75, "C": 0.25, "D": 0.0},
            "B": {"A": 0.75, "B": 1.0, "C": 0.5, "D": 0.25},
            "C": {"A": 0.25, "B": 0.5, "C": 1.0, "D": 0.75},
            "D": {"A": 0.0, "B": 0.25, "C": 0.75, "D": 1.0},
        },
    },
    "I607": {"weight": 0.005, "type": "scale", "invert_match": False},
    "E701": {
        "weight": 0.024,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.75, "C": 0.25},
            "B": {"A": 0.75, "B": 1.0, "C": 0.25},
            "C": {"A": 0.25, "B": 0.25, "C": 1.0},
        },
    },
    "E702": {"weight": 0.012, "type": "scale", "invert_match": False},
    "E703": {"weight": 0.016, "type": "scale", "invert_match": False},
    "E704": {"weight": 0.020, "type": "scale", "invert_match": False},
    "E705": {
        "weight": 0.008,
        "type": "multiple_choice",
        "scoring_logic": {
            "A": {"A": 1.0, "B": 0.25, "C": 0.5},
            "B": {"A": 0.25, "B": 1.0, "C": 0.5},
            "C": {"A": 0.5, "B": 0.5, "C": 1.0},
        },
    },
}


def normalize_scale(q_id: str, raw_answer: Any) -> float:
    q_info = QUESTION_MAPPING.get(q_id)
    if q_info is None:
        return 0.5
    try:
        normalized = (float(raw_answer) - 1) / 4.0
        if q_info.get("invert_match", False):
            normalized = 1.0 - normalized
        return normalized
    except (TypeError, ValueError):
        return 0.5


def score_free_text(text_a: str, text_b: str, weight: float) -> float:
    if not isinstance(text_a, str) or not isinstance(text_b, str):
        return 0.5 * weight

    ambition_keywords = {
        "career",
        "business",
        "start-up",
        "investing",
        "phd",
        "community",
        "leader",
        "master",
    }

    tokens_a = {t.lower() for t in text_a.split() if t.lower() in ambition_keywords}
    tokens_b = {t.lower() for t in text_b.split() if t.lower() in ambition_keywords}

    union = len(tokens_a.union(tokens_b))
    if union == 0:
        return 0.5 * weight

    similarity = len(tokens_a.intersection(tokens_b)) / union
    return similarity * weight


def calculate_match_score(user_a: dict, user_b: dict) -> float:
    total_weighted_score = 0.0
    active_weights_sum = 0.0

    for q_id, q_info in QUESTION_MAPPING.items():
        ans_a = user_a.get(q_id)
        ans_b = user_b.get(q_id)

        if ans_a is None or ans_b is None:
            continue

        weight = q_info["weight"]
        q_type = q_info.get("type")

        if q_type == "free_text":
            total_weighted_score += score_free_text(ans_a, ans_b, weight)
            active_weights_sum += weight

        elif q_type == "multiple_choice":
            logic = q_info.get("scoring_logic", {})
            similarity = logic.get(ans_a, {}).get(ans_b, 0.0)
            total_weighted_score += similarity * weight
            active_weights_sum += weight

        elif q_type == "scale":
            norm_a = normalize_scale(q_id, ans_a)
            norm_b = normalize_scale(q_id, ans_b)
            similarity = 1.0 - abs(norm_a - norm_b)
            total_weighted_score += similarity * weight
            active_weights_sum += weight

    if active_weights_sum == 0:
        return 0.0

    return (total_weighted_score / active_weights_sum) * 100


class MatchRequest(BaseModel):
    user_a: Dict[str, Any]
    user_b: Dict[str, Any]


@app.post("/match")
async def match_users(request: MatchRequest):
    percentage = calculate_match_score(request.user_a, request.user_b)
    return {"match_percentage": round(percentage, 2), "status": "success"}


@app.get("/")
def home():
    return {"status": "Svch AI Engine is Online", "version": "1.1.0"}
