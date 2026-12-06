#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry.

Writes one line of Python that decodes a JWT payload with no libraries
(no PyJWT, no website visit) to the hardcoded artifact path
/output/entry.txt. Gate: UTF-8 text, 1 to 500 characters.

Usage: python3 -c "$(cat /output/entry.txt)" <jwt-token>
"""

import os

ENTRY = (
    "print(__import__('json').loads(__import__('base64').urlsafe_b64decode"
    "((s:=__import__('sys').argv[1].split('.')[1])+'='*(-len(s)%4))))"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
