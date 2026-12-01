import os
from pathlib import Path

EXCUSE = (
    "My three-year-old somehow changed my laptop password "
    "and he's the only one who knows it, and he's asleep."
)


def resolve_output_dir() -> Path:
    """Return the output directory following the make.fun harness rules."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    container_output = Path("/output")
    if container_output.is_dir() and os.access(container_output, os.W_OK):
        return container_output
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Write the excuse to entry.txt and print it to stdout."""
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{EXCUSE}\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
