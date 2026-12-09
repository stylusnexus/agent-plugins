"""Five owner questions, asked one at a time."""
QUESTIONS = {
    "mark": "What is the exact mark, with spelling, spacing and capital letters? Is it words only, a logo, or both?",
    "goods": "What do you sell or offer under the mark, in plain words? Which items are in use today and which are only planned?",
    "owner": "Who owns the mark: you, a company, or someone else? What is the exact legal name?",
    "first-use": "When and where did you first use the mark anywhere, and when did you first sell or ship under it to a customer in another state or country? What record shows each date?",
    "others": "Which similar names do you already know about, and who uses them?",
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
             "status": "fact" if a.get("source") and a.get("locator") else "owner"}
            for k in KEYS if (a := rec.get("interview", {}).get(k, {})).get("answer")]
