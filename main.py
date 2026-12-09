#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the entry text to the output file resolved by the
make.fun output-path rules. Stdlib only.
"""

import os
import sys

ENTRY_TEXT = (
    "Swirl a spoonful of black garlic oil through the steaming broth "
    "until it turns smoky, glossy, and dark as a ramen shop's best bowl."
)


def resolve_output_path():
    """Resolve the output path in priority order.

    1. MAKEFUN_OUTPUT_DIR env var -> join "entry.txt" inside it.
    2. OUTPUT_PATH env var, used verbatim.
    3. A command-line argument (sys.argv[1] or sys.argv[2]):
       an existing directory -> join "entry.txt" inside it;
       otherwise a file path, used directly.
    4. Default /output/entry.txt.
    """
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    args = [a for a in sys.argv[1:3] if a]
    # An existing directory in either slot wins: join "entry.txt" in it.
    for arg in args:
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
    # Otherwise the first path-like argument is the output file.
    for arg in args:
        if os.sep in arg or arg.endswith(".txt"):
            return arg
    if args:
        return args[0]

    return "/output/entry.txt"


def main():
    # Write byte-identical entry text with no trailing newline.
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
