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


def read_image(path):
    # cv2.imread cannot open paths with non-ASCII characters on Windows
    try:
        return cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    except (OSError, cv2.error):
        return None


def get_embedding(app, path):
    image = read_image(path)
    if image is None:
        print(f"Skip {path}: cannot read image")
        return None

    faces = app.get(image)

    if len(faces) != 1:
        print(f"Skip {path}: {len(faces)} faces")
        return None

    embedding = faces[0].embedding
    return embedding / np.linalg.norm(embedding)


def add_images(files, cpu=False, embeddings=(), labels=()):
    app = get_app(cpu)
    embeddings = list(embeddings)
    labels = list(labels)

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


def load_database():
    if not os.path.exists(EMBEDDINGS) or os.path.getsize(EMBEDDINGS) == 0:
        return [], []
    return np.load(EMBEDDINGS), np.load(LABELS)


def build_database(cpu=False):
    os.makedirs(DATASET, exist_ok=True)
    files = [
        os.path.join(DATASET, f)
        for f in sorted(os.listdir(DATASET))
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    if not files:
        print(f"No images found in {DATASET}/")

    add_images(files, cpu)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--add", nargs="+", help="Add images without rebuilding database")
    parser.add_argument("--cpu", action="store_true")
    args = parser.parse_args()

    if args.add:
        add_images(args.add, args.cpu, *load_database())
    else:
        build_database(args.cpu)
