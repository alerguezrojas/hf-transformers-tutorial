from transformers import pipeline

ner = pipeline("ner", aggregation_strategy="simple")
print(ner("My name is Sylvain and I work at Hugging Face in Brooklyn."))