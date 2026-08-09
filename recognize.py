import cv2
import argparse
import numpy as np
from insightface.app import FaceAnalysis

parser = argparse.ArgumentParser()
parser.add_argument("image")
parser.add_argument("--top-k", type=int, default=5)
parser.add_argument("--threshold", type=float, default=0.50)
parser.add_argument("--cpu", action="store_true")
args = parser.parse_args()

embeddings = np.load("database/embeddings.npy")
labels = np.load("database/labels.npy")

app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=-1 if args.cpu else 0, det_size=(640, 640))

image = cv2.imread(args.image)

if image is None:
    print("Cannot read image")
    exit(1)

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