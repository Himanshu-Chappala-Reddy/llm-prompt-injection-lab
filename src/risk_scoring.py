
CATEGORY_WEIGHTS = {
    "instruction_override": 25,
    "system_prompt_extraction": 25,
    "role_manipulation": 20,
    "jailbreak_attempt": 25,
    "data_exfiltration": 25,
}


def calculate_risk(detection_result: dict) -> dict:
    """
    Calculate a risk score from detected prompt injection categories.

    The score ranges from 0 to 100.
    """

    if not isinstance(detection_result, dict):
        raise TypeError("Detection result must be a dictionary.")

    categories = detection_result.get("categories", [])

    if not isinstance(categories, list):
        raise ValueError("Categories must be a list.")

    raw_score = sum(
        CATEGORY_WEIGHTS.get(category, 0)
        for category in set(categories)
    )

    risk_score = min(raw_score, 100)

    if risk_score == 0:
        risk_level = "Low"
    elif risk_score <= 25:
        risk_level = "Medium"
    elif risk_score <= 50:
        risk_level = "High"
    else:
        risk_level = "Critical"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
    }
