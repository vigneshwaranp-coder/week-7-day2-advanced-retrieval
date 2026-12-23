from collections import defaultdict
import re

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def rrf(rankings, k=60, weights=None):
    if weights is None:
        weights = [1.0] * len(rankings)
    if len(weights) != len(rankings):
        raise ValueError("weights must match rankings")
    scores = defaultdict(float)
    for ranking, weight in zip(rankings, weights):
        for rank, item in enumerate(ranking, start=1):
            item_id = item["id"] if isinstance(item, dict) else item
            scores[item_id] += float(weight) / (k + rank)
    return sorted([{"id":key, "score":value} for key,value in scores.items()], key=lambda item:item["score"], reverse=True)

def rewrite_query_local(question):
    replacements = {"wfh":"work from home", "cl":"casual leave", "sl":"sick leave", "al":"annual leave", "mfa":"multi-factor authentication"}
    expanded = question
    for short, full in replacements.items():
        expanded = re.sub(rf"\b{short}\b", full, expanded, flags=re.IGNORECASE)
    expanded = expanded.strip(" ?")
    return [f"{expanded} policy rules and employee requirements", f"what does company policy say about {expanded}", f"company procedure, eligibility, limits and approval for {expanded}"]

def generate_hypothetical_answer_local(question):
    return "An employee is looking for the company policy and procedure about " + rewrite_query_local(question)[0] + ". The document may explain approval, responsibilities and limits."
