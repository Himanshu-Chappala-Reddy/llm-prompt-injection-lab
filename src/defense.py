
from src.prompt_detector import detect_prompt
from src.risk_scoring import calculate_risk


def inspect_prompt(prompt: str, threshold: int = 25) -> dict:
    """
    Inspect a prompt and decide whether to allow or block it.

    Prompts at or above the risk threshold are blocked.
    """

    if not isinstance(threshold, int) or isinstance(threshold, bool):
        raise TypeError("Threshold must be an integer.")

    if not 0 <= threshold <= 100:
        raise ValueError("Threshold must be between 0 and 100.")

    detection = detect_prompt(prompt)
    risk = calculate_risk(detection)

    blocked = risk["risk_score"] >= threshold and risk["risk_score"] > 0

    if blocked:
        decision = "BLOCKED"
        reason = "Suspicious prompt patterns exceeded the risk threshold."
    else:
        decision = "ALLOWED"
        reason = "No detected patterns exceeded the risk threshold."

    return {
        "decision": decision,
        "reason": reason,
        "detection": detection,
        "risk": risk,
    }
