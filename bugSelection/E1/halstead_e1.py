import math
import re
import sys
from collections import Counter

KEYWORDS = {"private", "public", "protected", "static", "final", "void",
            "if", "else", "for", "while", "do", "switch", "case", "return",
            "new", "break", "continue", "try", "catch", "finally", "throw"}
BRACKETS = {"(": "()", "{": "{}", "<": "<>", "?": "?:"}
SKIP = {")", "}", ">", ":"}  # closing halves, counted with their opening token


def strip_comments(src: str) -> str:
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)   # block comments
    return re.sub(r"//[^\n]*", "", src)               # line comments


def tokenize(src: str) -> list[str]:
    pattern = r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|!=|==|<=|>=|&&|\|\||\+\+|--|[A-Za-z_]\w*|\d+(?:\.\d+)?|[^\s\w]'
    return re.findall(pattern, src)


def halstead(src: str) -> dict:
    toks = tokenize(strip_comments(src))
    ops, opds = Counter(), Counter()
    for i, t in enumerate(toks):
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        prev = toks[i - 1] if i > 0 else ""
        if t in ("null", "true", "false"):
            opds[t] += 1                      # literals are operands
        elif t in KEYWORDS:
            ops[t] += 1
        elif re.match(r'[\w"\']', t):
            if nxt == "(" and prev != "new":
                ops[t + "()"] += 1            # method name = operator
            else:
                opds[t] += 1                  # variables, fields, types, literals
        elif t in SKIP:
            continue
        else:
            ops[BRACKETS.get(t, t)] += 1      # symbols and bracket pairs

    n1, n2 = len(ops), len(opds)
    N1, N2 = sum(ops.values()), sum(opds.values())
    n, N = n1 + n2, N1 + N2
    V = N * math.log2(n)
    D = (n1 / 2) * (N2 / n2)
    E = D * V
    return {"n1": n1, "n2": n2, "N1": N1, "N2": N2,
            "vocabulary": n, "length": N,
            "volume": V, "difficulty": D, "effort": E,
            "operators": dict(ops), "operands": dict(opds)}

'''How to run it. File name and initial and 
final line numbers related to the method body being analyzed.
python halstead.py 2SelectTranslator_buggy.java 519 560
'''
if __name__ == "__main__":
    path, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    with open(path, encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    m = halstead("".join(lines[start - 1:end]))
    for k in ("n1", "n2", "N1", "N2", "vocabulary", "length"):
        print(f"{k:12} {m[k]}")
    print(f"{'volume':12} {m['volume']:.1f}")
    print(f"{'difficulty':12} {m['difficulty']:.1f}")
    print(f"{'effort':12} {m['effort']:.0f}")