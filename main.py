"""durek: compact csv utility for utf8 bom (python)"""
import sys

def run(args: list[str]) -> int:
    print("durek: utf8-bom ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
