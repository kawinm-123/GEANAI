from pathlib import Path


def load_prompt(name, version, **kwargs):
    file_path = Path("prompts") / f"{name}_{version}.txt"
    prompt = file_path.read_text(encoding="utf-8")
    return prompt.format(**kwargs)


ticket = "I was charged twice for my order."


prompt = load_prompt("classifier", "v2", ticket=ticket)


print(prompt)