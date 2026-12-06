"""Best One Line of Python — writes the judged one-liner to entry.txt.

The one-liner defines and calls, in a single expression, a memoised
recursive Fibonacci function (walrus binds a name to an lru_cache-decorated
recursive lambda) and prints the 100th Fibonacci number.
"""

import os

ONE_LINER = "print((f:=__import__('functools').lru_cache(maxsize=None)(lambda n:n if n<2 else f(n-1)+f(n-2)))(100))"


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ONE_LINER)


if __name__ == "__main__":
    main()
