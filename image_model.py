from transformers import pipeline
from PIL import Image

classifier = pipeline(
    "zero-shot-image-classification",
    model="openai/clip-vit-base-patch32"
)

labels = [
    "Pongal festival",
    "Diwali festival",
    "Holi festival",
    "Ganesh Chaturthi",
    "Durga Puja",
    "Onam festival",
    "Indian temple",
    "Traditional Indian dress",
    "Tribal community",
    "Tribal women",
    "Folk dance",
    "Village celebration",
    "Cultural gathering",
    "Traditional jewelry",
    "Indian heritage",
    "Rajasthan culture",
    "Gujarat culture",
    "South Indian culture"
]


def analyze_image(image_path):

    image = Image.open(image_path)

    result = classifier(
        image,
        candidate_labels=labels
    )

    best_match = result[0]

    return best_match["label"]