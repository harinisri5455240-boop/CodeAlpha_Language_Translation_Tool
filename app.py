import re
import math
from collections import Counter
from nltk.tokenize import wordpunct_tokenize

print("===== FAQ CHATBOT =====")
print("Hello! Ask me a question.")
print("Type 'exit' to stop.\n")

faqs = {
    "What is Python?": "Python is a popular programming language.",
    "Who created Python?": "Python was created by Guido van Rossum.",
    "What is AI?": "AI stands for Artificial Intelligence.",
    "What is machine learning?": "Machine learning helps computers learn from data.",
    "What is a variable?": "A variable is used to store data.",
    "What is a function?": "A function is a reusable block of code.",
    "What is a loop?": "A loop repeats a set of instructions.",
    "What is HTML?": "HTML is used to create web pages."
}

def preprocess(text):
    text = text.lower()
    words = wordpunct_tokenize(text)
    words = [word for word in words if re.fullmatch(r"[a-z0-9]+", word)]
    return words

def cosine_similarity(words1, words2):
    count1 = Counter(words1)
    count2 = Counter(words2)

    common = set(count1) & set(count2)
    dot_product = sum(count1[word] * count2[word] for word in common)

    magnitude1 = math.sqrt(sum(value ** 2 for value in count1.values()))
    magnitude2 = math.sqrt(sum(value ** 2 for value in count2.values()))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)

questions = list(faqs.keys())
processed_faqs = [preprocess(q) for q in questions]

while True:
    user_question = input("You: ")

    if user_question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    user_words = preprocess(user_question)

    scores = [
        cosine_similarity(user_words, faq_words)
        for faq_words in processed_faqs
    ]

    best_match = scores.index(max(scores))

    if scores[best_match] > 0:
        print("Bot:", list(faqs.values())[best_match])
    else:
        print("Bot: Sorry, I don't know the answer.")

    print()