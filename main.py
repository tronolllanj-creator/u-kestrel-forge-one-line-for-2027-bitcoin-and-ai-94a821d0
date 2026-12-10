"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint that writes a specific prediction about AI agents and Bitcoin transactions
to the configured output directory and optionally to the default /output directory.
"""

import os

LINE = "Probably by 2027, the first universal machine-readable protocol standard will let autonomous AI agents negotiate and settle Bitcoin transactions via second-layer channels."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validate content
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    
    # Ensure exactly one line
    if content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Content must contain exactly one line")

    # Write to primary output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
""
