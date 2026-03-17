from transformers import pipeline

generator = pipeline("text-generation")
generation = generator ("In this course, we will teach you to")

print(generation)