from pathlib import Path

GRIEVANCES = (
    "You water me on a schedule invented by guilt, "
    "rotate me like a rotisserie chicken, and call it love"
)
VERDICT = "I am photosynthesizing out of spite."


def build_entry() -> str:
    return "; ".join((GRIEVANCES, VERDICT))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
