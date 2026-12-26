import argparse
import numpy as np
from build_database import get_app, load_database, read_image

parser = argparse.ArgumentParser()
parser.add_argument("image")
parser.add_argument("--top-k", type=int, default=5)
parser.add_argument("--threshold", type=float, default=0.50)
parser.add_argument("--cpu", action="store_true")
args = parser.parse_args()

embeddings, labels = load_database()

if len(embeddings) == 0:
    print("Database is empty: put photos in dataset/ and build the database first")
    exit(1)

image = read_image(args.image)

if image is None:
    print(f"Cannot read image: {args.image}")
    exit(1)

app = get_app(args.cpu)

faces = app.get(image)

if not faces:
    print("No face detected")
    exit(0)

for i, face in enumerate(faces, 1):
    embedding = face.embedding
    embedding /= np.linalg.norm(embedding)

    scores = embeddings @ embedding
    indices = np.argsort(scores)[::-1][:args.top_k]

    print(f"\nFace {i}:")

    for rank, index in enumerate(indices, 1):
        score = scores[index]
        status = "MATCH" if score >= args.threshold else "UNKNOWN"

        print(
            f"  {rank}. {labels[index]} "
            f"Similarity={score:.4f} [{status}]"
        )
