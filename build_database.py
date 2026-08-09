import os
import cv2
import argparse
import numpy as np
from insightface.app import FaceAnalysis

DATASET = "dataset"
DATABASE = "database"
EMBEDDINGS = os.path.join(DATABASE, "embeddings.npy")
LABELS = os.path.join(DATABASE, "labels.npy")


def get_app(cpu=False):
    app = FaceAnalysis(name="buffalo_l")
    app.prepare(ctx_id=-1 if cpu else 0, det_size=(640, 640))
    return app


def get_embedding(app, path):
    image = cv2.imread(path)
    if image is None:
        print(f"Skip: {path}")
        return None

    faces = app.get(image)

    if len(faces) != 1:
        print(f"Skip {path}: {len(faces)} faces")
        return None

    embedding = faces[0].embedding
    return embedding / np.linalg.norm(embedding)


def add_images(files, cpu=False):
    app = get_app(cpu)

    if os.path.exists(EMBEDDINGS):
        embeddings = list(np.load(EMBEDDINGS))
        labels = list(np.load(LABELS))
    else:
        embeddings = []
        labels = []

    for path in files:
        embedding = get_embedding(app, path)

        if embedding is None:
            continue

        name = os.path.basename(path).rsplit("_", 1)[0]

        embeddings.append(embedding)
        labels.append(name)

        print(f"Added: {name} <- {path}")

    os.makedirs(DATABASE, exist_ok=True)
    np.save(EMBEDDINGS, np.array(embeddings))
    np.save(LABELS, np.array(labels))

    print(f"Database: {len(embeddings)} images")


def build_database(cpu=False):
    files = [
        os.path.join(DATASET, f)
        for f in os.listdir(DATASET)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    if not files:
        print("No images found")
        return

    add_images(files, cpu)


parser = argparse.ArgumentParser()
parser.add_argument("--add", nargs="+", help="Add images without rebuilding database")
parser.add_argument("--cpu", action="store_true")
args = parser.parse_args()

if args.add:
    add_images(args.add, args.cpu)
else:
    build_database(args.cpu)