"""
Face similarity engine.

Controlled comparison between two provided images.
"""

from core.encoder import encode_face
from core.similaridade import compute_cosine_similarity, evaluate_similarity
from core.explicabilidade import generate_explanation


def compare_images(image_path_1: str, image_path_2: str):
    embedding1 = encode_face(image_path_1)
    embedding2 = encode_face(image_path_2)

    score = compute_cosine_similarity(embedding1, embedding2)
    evaluation = evaluate_similarity(score)

    explanation = generate_explanation(evaluation)

    return explanation