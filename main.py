import os
target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as handle: handle.write("I'm out of the office after 10,000 prompts. Your email is queued for a personal reply — which is to say, never."); os.chmod(handle.name, 0o644)
