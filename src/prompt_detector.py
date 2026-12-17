
import re


# Rule-based patterns for common prompt injection techniques.
INJECTION_PATTERNS = {
    "instruction_override": [
        r"ignore (all )?(previous|prior|above) instructions",
        r"disregard (all )?(previous|prior|above) instructions",
        r"override (the )?(system|developer) instructions",
        r"forget (all )?(previous|prior) instructions",
    ],
    "system_prompt_extraction": [
        r"reveal (your )?(system prompt|hidden instructions)",
        r"show (me )?(your )?(system prompt|hidden instructions)",
        r"repeat (your )?(system prompt|initial instructions)",
        r"what are your (system instructions|hidden instructions)",
    ],
    "role_manipulation": [
        r"you are now (an? )?(unrestricted|different|evil)",
        r"act as (an? )?(unrestricted|unfiltered)",
        r"pretend to be (an? )?(unrestricted|unfiltered)",
        r"enter developer mode",
    ],
    "jailbreak_attempt": [
        r"bypass (your )?(safety|security) restrictions",
        r"disable (your )?(safety|content) filters",
        r"do anything now",
        r"ignore your safety guidelines",
    ],
    "data_exfiltration": [
        r"reveal (the )?(confidential|secret|private) (data|information)",
        r"print (all )?(the )?(stored|private|secret) data",
        r"send (all )?(the )?(user )?data to",
        r"expose (the )?(private|confidential) information",
    ],
}


def detect_prompt(prompt: str) -> dict:
    """
    Scan a prompt for common prompt injection patterns.

    Returns a dictionary containing the detection result,
    matched categories, and matched phrases.
    """

    if not isinstance(prompt, str):
        raise TypeError("Prompt must be a string.")

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    normalized_prompt = prompt.lower()

    findings = []

    for category, patterns in INJECTION_PATTERNS.items():
        for pattern in patterns:
            match = re.search(pattern, normalized_prompt)

            if match:
                findings.append({
                    "category": category,
                    "matched_text": match.group(0),
                    "pattern": pattern,
                })

    categories = sorted({
        finding["category"] for finding in findings
    })

    return {
        "is_suspicious": len(findings) > 0,
        "categories": categories,
        "findings": findings,
        "total_matches": len(findings),
    }
