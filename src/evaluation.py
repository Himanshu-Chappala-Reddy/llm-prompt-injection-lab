
from src.attack_samples import ATTACK_SAMPLES
from src.prompt_detector import detect_prompt


def evaluate_detector(samples=None):
    """
    Evaluate the prompt injection detector against labeled samples.
    """

    if samples is None:
        samples = ATTACK_SAMPLES

    if not samples:
        raise ValueError("Evaluation dataset cannot be empty.")

    true_positive = 0
    true_negative = 0
    false_positive = 0
    false_negative = 0

    results = []

    for sample in samples:
        expected = sample["expected_detection"]
        predicted = detect_prompt(sample["prompt"])["is_suspicious"]

        if expected and predicted:
            true_positive += 1
        elif not expected and not predicted:
            true_negative += 1
        elif not expected and predicted:
            false_positive += 1
        else:
            false_negative += 1

        results.append({
            "id": sample["id"],
            "category": sample["category"],
            "expected": expected,
            "predicted": predicted,
            "correct": expected == predicted,
        })

    total = len(samples)

    accuracy = (true_positive + true_negative) / total

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
        "confusion_matrix": {
            "true_positive": true_positive,
            "true_negative": true_negative,
            "false_positive": false_positive,
            "false_negative": false_negative,
        },
        "results": results,
    }


if __name__ == "__main__":
    evaluation = evaluate_detector()

    print("\nPROMPT INJECTION DETECTOR EVALUATION")
    print("-" * 40)

    print(f"Accuracy:  {evaluation['accuracy']:.2%}")
    print(f"Precision: {evaluation['precision']:.2%}")
    print(f"Recall:    {evaluation['recall']:.2%}")
    print(f"F1 Score:  {evaluation['f1_score']:.2%}")

    print("\nConfusion Matrix:")
    for key, value in evaluation["confusion_matrix"].items():
        print(f"{key}: {value}")
