"""Recompute the numbers in evals/README.md from results.json."""
import json, math, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), encoding="utf-8"))
n = lambda d, arm, v, r=range(8): sum(d[arm]["marks"][i] == v for i in r)
for arm in ("with", "without"):
    print(arm, "met", sum(n(d, arm, "1") for d in D) / len(D), "contradicted", sum(n(d, arm, "0") for d in D) / len(D),
          "| ambiguous phrases right", sum(n(d, arm, "1", (0, 1)) for d in D) / (2 * len(D)),
          "wrong", sum(n(d, arm, "0", (0, 1)) for d in D) / (2 * len(D)))
diff = [n(d, "with", "1") - n(d, "without", "1") for d in D]
mean = sum(diff) / len(diff)
sd = math.sqrt(sum((x - mean) ** 2 for x in diff) / (len(diff) - 1))
print("difference %.2f +- %.2f" % (mean, 1.96 * sd / math.sqrt(len(diff))),
      "win/tie/loss", sum(x > 0 for x in diff), sum(x == 0 for x in diff), sum(x < 0 for x in diff))
