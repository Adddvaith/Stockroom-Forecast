# Stockroom Forecast

Backtest weekly inventory demand and estimate a replenishment quantity.

Daily units must be chronological and uninterrupted. Each walk-forward fold fits a ridge model on lagged demand and weekday harmonics using only prior days. The last 14 days determine whether the model beats a seasonal naive forecast. A high residual quantile supplies a one-day buffer. This is a heuristic for a one-day lead time. Stockouts and promotions are not modeled.

## Run locally

Use Python 3.12 in a virtual environment. The default run uses the included synthetic fixture.

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

Copy [sample.json](sample.json) to `private-input.json`, edit the values and run `python main.py private-input.json`. Keep sensitive records out of version control.

## Example result

~~~json
{
  "mae": {
    "ridge": 3.2950835347690317,
    "weekly": 5.357142857142857
  },
  "selected": "ridge",
  "forecast": 44.55173403407164,
  "buffer": 5.776240766812973,
  "order": 14
}
~~~

