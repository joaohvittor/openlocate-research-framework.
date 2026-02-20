"""
Suspect comparison module.

Performs controlled comparison between two manually provided images.

This module does NOT perform:
- Database search
- Identification
- Classification
"""

from modules.face_similarity.engine import compare_images


def compare_suspect_images(reference_image: str, candidate_image: str):
    return compare_images(reference_image, candidate_image)