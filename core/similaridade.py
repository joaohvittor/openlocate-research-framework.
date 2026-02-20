"""
Similarity engine.

Computes cosine similarity between two embeddings.
"""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def compute_cosine_similarity(embedding1, embedding2):
    vec1 = np.array(embedding1).reshape(1, -1)
    vec2 = np.array(embedding2).reshape(1, -1)

    score = cosine_similarity(vec1, vec2)[0][0]
    return float(score)


def evaluate_similarity(score: float, threshold: float = 0.75):
    """
    Returns similarity interpretation.
    """

    if score >= threshold:
        level = "High similarity"
    elif score >= threshold - 0.10:
        level = "Moderate similarity"
    else:
        level = "Low similarity"

    return {
        "similarity_score": round(score, 4),
        "threshold": threshold,
        "confidence_level": level,
        "human_review_required": True
    }