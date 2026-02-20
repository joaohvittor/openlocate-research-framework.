"""
Face encoding module.

Uses DeepFace to generate facial embeddings.

No embeddings are stored persistently.
"""

from deepface import DeepFace


def encode_face(image_path: str, model_name="Facenet"):
    """
    Generates embedding vector for a face.

    Returns:
        embedding (list[float])
    """

    try:
        representation = DeepFace.represent(
            img_path=image_path,
            model_name=model_name,
            enforce_detection=True
        )

        embedding = representation[0]["embedding"]
        return embedding

    except Exception as e:
        raise RuntimeError(f"Encoding failed: {str(e)}")