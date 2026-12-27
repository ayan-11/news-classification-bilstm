
from app.model import NewsClassifier
import os

MODEL_PATH = os.path.join(
    "artifacts",
    "news_bilstm_model.pth"
)

classifier = NewsClassifier(MODEL_PATH)

article = """
Apple announces a new artificial intelligence chip
designed to improve the performance of its latest devices.
"""

result = classifier.predict(article)

print("News Classification Result")
print("---------------------------")

print("Predicted Category:", result["predicted_category"])
print("Confidence:", result["confidence"], "%")

print("\nCategory Probabilities:")

for category, probability in result["probabilities"].items():
    print(f"{category}: {probability}%")
