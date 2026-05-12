import os
import sys
from pathlib import Path

def write_env(ollama_url: str, enable: bool = True, generation_model: str = "gpt-oss:20b"):
    env_path = Path(__file__).resolve().parents[1] / ".env"
    lines = []
    if env_path.exists():
        lines = env_path.read_text().splitlines()
    # Build new env entries (replace existing keys if present)
    kv = {
        "ENABLE_LLM_DRAFTING": "true" if enable else "false",
        "OLLAMA_BASE_URL": ollama_url,
        "GENERATION_MODEL": generation_model,
    }
    # Update or append
    new_lines = []
    keys_handled = set()
    for l in lines:
        if "=" in l and not l.strip().startswith("#"):
            k = l.split("=", 1)[0].strip()
            if k in kv:
                new_lines.append(f"{k}={kv[k]}")
                keys_handled.add(k)
                continue
        new_lines.append(l)
    for k, v in kv.items():
        if k not in keys_handled:
            new_lines.append(f"{k}={v}")
    env_path.write_text("\n".join(new_lines) + "\n")
    print(f"Wrote {env_path} with OLLAMA_BASE_URL={ollama_url} and ENABLE_LLM_DRAFTING={kv['ENABLE_LLM_DRAFTING']}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python scripts/set_ollama_env.py <OLLAMA_BASE_URL> [generation_model]")
        sys.exit(1)
    url = sys.argv[1]
    gm = sys.argv[2] if len(sys.argv) > 2 else "gpt-oss:20b"
    write_env(url, enable=True, generation_model=gm)
