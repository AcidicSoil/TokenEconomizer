"""Link the standalone agent skill without replacing an existing installation."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", action="append", type=Path,
                        help="skill discovery directory (repeatable; default ~/.agents/skills)")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "skills" / "tokeneconomizer"
    if not (source / "SKILL.md").is_file():
        parser.error(f"missing skill: {source}")
    roots = args.skills_dir or [Path.home() / ".agents" / "skills"]
    destinations = list(dict.fromkeys(root.expanduser().resolve() / source.name
                                      for root in roots))
    for dest in destinations:
        if dest.is_symlink() and dest.resolve() == source:
            continue
        if dest.exists() or dest.is_symlink():
            parser.error(f"refusing to replace existing skill: {dest}")
    for dest in destinations:
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.is_symlink():
                dest.symlink_to(source, target_is_directory=True)
            if dest.resolve() != source or not (dest / "SKILL.md").is_file():
                parser.error(f"skill link did not resolve: {dest}")
        except OSError as exc:
            parser.error(str(exc))
        print(f"{dest} -> {source}")


if __name__ == "__main__":
    main()
