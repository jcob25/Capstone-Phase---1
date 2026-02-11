from transformers import pipeline

# load emotion detection model
emotion_model = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base"
)

def detect_emotion(text):
    results = emotion_model(text)

    # results look like: [{'label': 'sadness', 'score': 0.98}]
    top_emotion = results[0]['label']

    return top_emotion
