"""Write the one-line cat description to <output>/entry.txt.

Stdlib only. No network calls.
"""

import os
import sys

def cat_line():
    """Return the one-line cat description."""
    return (
        "Cosmo, missing his left ear since the 2019 Barnstorm fire, "
        "eats only the gravy from his saucer at 5:47 p.m., leaving "
        "the meat cubes to dry into little brown beads on the linoleum."
    )


def write_entry(output_dir, line):
    """Write the line plus a newline to <output_dir>/entry.txt."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main(argv):
    line = cat_line()
    output_dir = resolve_output_dir(argv)
    path = write_entry(output_dir, line)
    print("wrote %s (%d chars + newline)" % (path, len(line)))
    print(line)
    return 0


def resolve_output_dir(argv):
    """Resolve the output directory from argv, env, or the default."""
    if "--output-dir" in argv:
        index = argv.index("--output-dir")
        if index + 1 < len(argv):
            return argv[index + 1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
