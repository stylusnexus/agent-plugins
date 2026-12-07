"""Five inventor questions, asked one at a time."""
QUESTIONS = {
    "baseline": "What is the closest known way to solve the problem?",
    "difference": "Which technical step, component, or arrangement differs?",
    "effect": "What changes because of that difference? What example, test, or measurement supports it?",
    "alternatives": "Which alternatives were tried, and where did they fall short?",
    "contribution": "Who contributed to the specific difference, and what dated record supports that account?",
}
KEYS = list(QUESTIONS)


def next_question(rec):
    done = rec.get("interview", {})
    for key in KEYS:
        if not done.get(key, {}).get("answer"):
            return {"key": key, "question": QUESTIONS[key]}
    return None


def summary(rec):
    return [{"key": k, "answer": a["answer"], "source": a.get("source", ""),
             "status": "documented" if a.get("source") and a.get("locator") else "reported"}
            for k in KEYS if (a := rec.get("interview", {}).get(k, {})).get("answer")]
