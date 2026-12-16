"""Check the release version and select its changelog section without publishing."""

import argparse
import re
from pathlib import Path


def prepare(citation, changelog, tag=None):
    versions = re.findall(
        r"""^version:[ \t]*(['"]?)([^'"\s]+)\1[ \t]*$""", citation, re.MULTILINE
    )
    if len(versions) != 1:
        raise ValueError("expected one top-level version in CITATION.cff")
    version = versions[0][1]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?", version):
        raise ValueError("invalid version in CITATION.cff")
    if tag is not None and tag.removeprefix("v") != version:
        raise ValueError("tag must match the version in CITATION.cff")

    sections = re.split(r"^## \[([^\]\n]+)\][^\n]*$", changelog, flags=re.MULTILINE)
    matches = [body.strip() for key, body in zip(sections[1::2], sections[2::2]) if key == version]
    if len(matches) != 1 or not matches[0]:
        raise ValueError("expected one nonempty changelog section for " + version)
    return version, matches[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag")
    parser.add_argument("--notes-file", type=Path)
    args = parser.parse_args()
    try:
        version, notes = prepare(
            Path("CITATION.cff").read_text(encoding="utf-8"),
            Path("CHANGELOG.md").read_text(encoding="utf-8"),
            args.tag,
        )
    except ValueError as error:
        parser.error(str(error))
    if args.notes_file:
        args.notes_file.write_text(notes + "\n", encoding="utf-8")
    print(version)


if __name__ == "__main__":
    main()
