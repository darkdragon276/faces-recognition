# Face Recognition

Face recognition using InsightFace (RetinaFace + ArcFace).

## Structure

    faces-recognition/
    ├── .github/
    │   └── workflows/
    │       └── update-embeddings.yml
    ├── database/
    │   ├── embeddings.npy
    │   └── labels.npy
    ├── dataset/
    │   ├── NguyenVanA_1.png
    │   ├── NguyenVanA_2.png
    │   └── ...
    ├── build_database.py
    ├── recognize.py
    ├── requirements.txt
    ├── setup.bat
    └── README.md

## 1. Setup on Windows

Run:

    setup.bat

The script creates a Python virtual environment and installs all dependencies.

Activate the environment:

    venv\Scripts\activate

## 2. Dataset

Put face images directly into `dataset/`.

Filename format:

    <Name>_<ID>.<extension>

Example:

    dataset/
    ├── NguyenVanA_1.png
    ├── NguyenVanA_2.png
    ├── NguyenVanB_1.png
    └── NguyenVanB_2.png

Each image should contain exactly one face.

## 3. Build Database

Build the database from all dataset images:

    python build_database.py

For CPU:

    python build_database.py --cpu

The generated database:

    database/
    ├── embeddings.npy
    └── labels.npy

Run this again if the dataset is changed locally.

## 4. Add New Images

New people/images can be added without rebuilding the existing embeddings:

    python build_database.py --add dataset/NguyenVanC_1.png dataset/NguyenVanC_2.png

For CPU:

    python build_database.py --add dataset/NguyenVanC_1.png --cpu

## 5. Recognize Image

Run:

    python recognize.py test.jpg

Example:

    Face 1:
      1. NguyenVanA Similarity=0.8234 [MATCH]
      2. NguyenVanB Similarity=0.6212 [MATCH]
      3. NguyenVanC Similarity=0.5102 [MATCH]
      4. NguyenVanD Similarity=0.4211 [UNKNOWN]
      5. NguyenVanE Similarity=0.3987 [UNKNOWN]

## 6. Top-K

Default is Top-5.

Change to Top-10:

    python recognize.py test.jpg --top-k 10

## 7. Threshold

Default:

    0.50

Change threshold:

    python recognize.py test.jpg --threshold 0.60

Higher threshold:
- Fewer false matches
- More Unknown results

Lower threshold:
- More matches
- Higher risk of incorrect identification

`Similarity` is the cosine similarity between the query face and database embeddings.

## 8. CPU / GPU

GPU is used by default:

    python recognize.py test.jpg

Force CPU:

    python recognize.py test.jpg --cpu

For NVIDIA GPU:

    pip uninstall onnxruntime
    pip install onnxruntime-gpu

For CPU:

    pip install onnxruntime

## 9. GitHub Actions

The GitHub Action automatically updates the face embeddings when files under `dataset/` are changed.

Workflow:

    git add dataset/
    git commit -m "add new face"
    git push

GitHub Actions will:

1. Install Python.
2. Install dependencies.
3. Run `build_database.py --cpu`.
4. Update `database/embeddings.npy`.
5. Update `database/labels.npy`.
6. Commit the updated database.

Workflow file:

    .github/workflows/update-embeddings.yml

## 10. Important

Do not manually edit:

    database/embeddings.npy
    database/labels.npy

The files are generated automatically from the images in `dataset/`.

The recognition threshold should be calibrated using real test images before deployment.