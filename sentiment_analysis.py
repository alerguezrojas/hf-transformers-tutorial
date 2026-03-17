from transformers import pipeline

classifier = pipeline("sentiment-analysis")
classification = classifier("I love this product! It works great and exceeded my expectations.")
print(classification)

classification = classifier(
    ["I've been waiting for a HuggingFace course my whole life.", "I hate this so much!"]
)
print(classification)