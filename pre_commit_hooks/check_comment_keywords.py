import argparse
import os
import sys
import tokenize

# Map file extensions to their comment prefixes
COMMENT_PREFIXES = {
    ".js": "//",
    ".ts": "//",
    ".rs": "//",
    ".c": "//",
    ".cpp": "//",
    ".h": "//",
    ".hpp": "//",
}


def check_python(filename, search_terms):
    """
    Uses Python's tokenizer to accurately find comments.
    """
    errors = []
    try:
        with open(filename, "rb") as f:
            tokens = tokenize.tokenize(f.readline)
            for token in tokens:
                if token.type == tokenize.COMMENT:
                    # token.string includes the '#'. We strip it and whitespace.
                    comment_content = token.string.lstrip("#").lstrip()

                    for term in search_terms:
                        if comment_content.startswith(term):
                            errors.append((token.start[0], term))
    except tokenize.TokenError:
        # Handle cases where syntax is invalid, though pre-commit usually
        # runs after syntax checkers.
        pass
    except Exception as e:
        print(f"Error parsing {filename}: {e}")

    return errors


def check_generic(filename, search_terms, prefix):
    """
    Basic text scanning for other languages using specific prefixes.
    """
    errors = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                if prefix in line:
                    # Split on the *first* occurrence of the comment prefix
                    _, _, content = line.partition(prefix)
                    content = content.lstrip()

                    for term in search_terms:
                        if content.startswith(term):
                            errors.append((i, term))
    except UnicodeDecodeError:
        # Skip binary files or weird encodings
        pass

    return errors


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("filenames", nargs="*", help="Filenames to check")
    parser.add_argument(
        "--search",
        action="append",
        help="String to check for (can be used multiple times). Defaults to DONOTCOMMIT.",
    )
    args = parser.parse_args(argv)

    # Set default if no search terms provided
    search_terms = args.search if args.search else ["DONOTCOMMIT"]

    ret = 0

    for filename in args.filenames:
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        file_errors = []

        if ext == ".py":
            file_errors = check_python(filename, search_terms)
        elif ext in COMMENT_PREFIXES:
            file_errors = check_generic(filename, search_terms, COMMENT_PREFIXES[ext])

        # If we found errors, print them and set return code to 1
        if file_errors:
            for line_num, term in file_errors:
                print(f'{filename}:{line_num}: Found "{term}" in comment.')
            ret = 1

    return ret


if __name__ == "__main__":
    raise SystemExit(main())
