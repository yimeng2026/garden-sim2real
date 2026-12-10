"""自测：已知差距的合成配对，指标必须复算一致（数值来自构造，非伪造）。"""
import csv
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pf = os.path.join(HERE, "tools", "_pairs.csv")
pairs = [("c%d" % i, 100.0 + i, 100.0 + i + 2.0) for i in range(10)]  # 已知 bias=-2, rmse=2
with open(pf, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["condition", "sim", "real"])
    for r in pairs:
        w.writerow(r)
r = subprocess.run([sys.executable, os.path.join(HERE, "tools", "gap_metrics.py"),
                    "--pairs", pf, "--threshold", "1.0"],
                   capture_output=True, text=True, timeout=300)
out = json.loads(r.stdout)
assert abs(out["bias"] - (-2.0)) < 1e-9, out
assert abs(out["rmse"] - 2.0) < 1e-9, out
assert out["verdict"] == "未通过", out
print("selftest OK: bias=%.1f rmse=%.1f verdict=%s" % (out["bias"], out["rmse"], out["verdict"]))
