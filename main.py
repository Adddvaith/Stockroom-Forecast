import json

import numpy as np
from sklearn.linear_model import Ridge


def run(d):
    y = np.asarray(d["units"], float)
    if len(y) < 35 or np.any(y < 0):
        raise ValueError("Need 35 nonnegative observations")

    def features(i):
        return [
            i,
            y[i - 1],
            y[i - 7],
            y[i - 7 : i].mean(),
            np.sin(i * 2 * np.pi / 7),
            np.cos(i * 2 * np.pi / 7),
        ]

    def predict(i):
        m = Ridge().fit([features(j) for j in range(7, i)], y[7:i])
        return max(0, float(m.predict([features(i)])[0]))

    n = len(y)
    errors = {
        "ridge": y[-14:] - [predict(i) for i in range(n - 14, n)],
        "weekly": y[-14:] - y[-21:-7],
    }
    mae = {k: float(np.abs(v).mean()) for k, v in errors.items()}
    best = min(mae, key=mae.get)
    tomorrow = predict(n) if best == "ridge" else float(y[-7])
    buffer = max(0, float(np.quantile(errors[best], 0.9)))
    return dict(
        mae=mae,
        selected=best,
        forecast=tomorrow,
        buffer=buffer,
        order=max(0, int(np.ceil(tomorrow + buffer - d["on_hand"]))),
    )


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(
        description="Backtest weekly inventory demand and estimate a replenishment quantity."
    )
    parser.add_argument("input", nargs="?", default="sample.json")

    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    print(json.dumps(run(payload), indent=2, ensure_ascii=False, allow_nan=False))
