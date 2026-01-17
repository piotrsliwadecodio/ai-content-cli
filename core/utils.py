import subprocess
import json
import sys

def call_llm(prompt: str, model: str = "mistral") -> str:
    """
    Calls Ollama locally and returns raw model output.
    """

    try:
        process = subprocess.run(
            ["ollama", "run", model],
            input=prompt,
            capture_output=True,
            text=True,
            check=True
        )
        return process.stdout.strip()

    except subprocess.CalledProcessError as e:
        print("[LLM ERROR]")
        print(e.stderr)
        sys.exit(1)
