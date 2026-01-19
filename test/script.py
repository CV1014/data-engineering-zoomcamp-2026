from pathlib import Path

current_dir = Path.cwd()
current_file = Path(__file__).name

print(f"Current working directory: {current_dir}")

for filepath in current_dir.iterdir():
    # Skip current script file (script.py)
    if filepath.name == current_file:
        continue
    print(f" - {filepath.name}")

    if filepath.is_file():
        content = filepath.read_text()
        print(f"   Content: {content}")