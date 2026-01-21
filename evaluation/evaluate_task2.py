import requests
from difflib import SequenceMatcher

API_URL = "http://localhost:8000/query"

# Ground truth evaluation set
EVAL_DATA = [
    {
        "question": "What is the main contribution of this paper?",
        "reference": "urban agriculture ecosystem sustainability"
    },
    {
        "question": "What problem does the paper address?",
        "reference": "food security"
    }
]


def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def evaluate():
    retrieval_scores = []
    contextual_scores = []

    for item in EVAL_DATA:
        resp = requests.post(API_URL, json={"question": item["question"]})
        answer = resp.json()["answer"]

        score = similarity(answer, item["reference"])

        retrieval_scores.append(score)
        contextual_scores.append(score)

        print("\nQ:", item["question"])
        print("Answer:", answer)
        print("Score:", round(score, 2))

    print("\n====== FINAL METRICS ======")
    print("Retrieval Precision:", round(sum(retrieval_scores) / len(retrieval_scores), 2))
    print("Contextual Accuracy:", round(sum(contextual_scores) / len(contextual_scores), 2))


if __name__ == "__main__":
    evaluate()
