"""
Command-line interface for controlled execution.

This CLI does NOT support batch processing or database search.
Only manual comparison between two provided images.
"""

import argparse
from modulos.similaridade_facial.motor import compare_images

def main():
    parser = argparse.ArgumentParser(description="OpenLocate Face Similarity Tool")
    parser.add_argument("--img1", required=True, help="Path to first image")
    parser.add_argument("--img2", required=True, help="Path to second image")

    args = parser.parse_args()

    result = compare_images(args.img1, args.img2)

    print(result)

if __name__ == "__main__":
    main()