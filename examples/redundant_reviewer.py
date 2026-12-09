"""Small deterministic example: no live LLM or network calls."""


def baseline(task, model, published):
    decision = model("decide", task)
    model("review", decision)  # Return value is ignored.
    if decision == "publish":
        published.add(task)
        return task
    return None


def candidate(task, model, published):
    decision = model("decide", task)
    if decision == "publish":
        published.add(task)
        return task
    return None


def run(handler):
    calls = []
    published = set()

    def model(action, data):
        calls.append(action)
        return "publish" if action == "decide" and data == "A" else "skip"

    results = [handler(task, model, published) for task in ("A", "A", "B")]
    assert results == ["A", "A", None]
    assert published == {"A"}
    return len(calls)


if __name__ == "__main__":
    before = run(baseline)
    after = run(candidate)
    assert (before, after) == (6, 3)
    print(f"Model-call stubs: {before} -> {after}; outputs and final state unchanged")
