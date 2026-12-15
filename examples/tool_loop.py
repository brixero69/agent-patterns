"""Minimal tool loop with a step limit. The 'model' is a stub so it runs offline."""
MAX_STEPS = 5

def add(a, b):
    return a + b

TOOLS = {"add": add}

def fake_model(history):
    # Stand-in for an LLM: first asks for a tool, then answers.
    if not any(m["role"] == "tool" for m in history):
        return {"tool": "add", "args": {"a": 2, "b": 40}}
    return {"final": f"The answer is {history[-1]['content']}."}

def run(task):
    history = [{"role": "user", "content": task}]
    for step in range(MAX_STEPS):
        out = fake_model(history)
        if "final" in out:
            return out["final"]
        result = TOOLS[out["tool"]](**out["args"])
        history.append({"role": "tool", "content": result})
        print(f"step {step}: {out['tool']}({out['args']}) -> {result}")
    return "Stopped: step limit reached."

if __name__ == "__main__":
    print(run("What is 2 + 40?"))
