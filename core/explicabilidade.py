"""
Explainability layer.

Provides contextual interpretation of similarity scores.
"""


def generate_explanation(result: dict):
    explanation = {
        "summary": (
            "This similarity score represents vector proximity "
            "between facial embeddings. It does NOT confirm identity."
        ),
        "score_details": result,
        "limitations": [
            "Lighting conditions affect results",
            "Age differences may reduce similarity",
            "Camera quality impacts embedding accuracy",
            "Similarity score is probabilistic"
        ],
        "decision_policy": (
            "Result must be evaluated by authorized human professionals. "
            "This tool cannot determine identity or guilt."
        )
    }

    return explanation