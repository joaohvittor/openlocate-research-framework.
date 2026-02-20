"""
Image preprocessing module.

Performs:
- Image loading
- Resize normalization
- Basic lighting normalization

No image storage is performed.
"""

import cv2


def load_image(image_path: str):
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Could not load image: {image_path}")

    return image


def resize_image(image, size=(224, 224)):
    return cv2.resize(image, size)


def normalize_lighting(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    return equalized


def preprocess(image_path: str):
    image = load_image(image_path)
    image = resize_image(image)
    return image