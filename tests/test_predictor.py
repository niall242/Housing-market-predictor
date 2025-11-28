import numpy as np
from modules.predictor import Predictor


def make_tiny_series(n=10):
    """
    make a simple straight-line trend: y = 2x + 5
    returns X_train, y_train, X_val, y_val
    """
    x = np.arange(n).reshape(-1, 1)
    y = 2 * x.ravel() + 5
    split = n - 3  # last 3 points used for "validation"
    return x[:split], y[:split], x[split:], y[split:]


def test_forecast_returns_expected_shape():
    X_train, y_train, _, _ = make_tiny_series()
    predictor = Predictor()
    predictor.train(X_train, y_train)

    X_future = np.arange(10, 15).reshape(-1, 1)
    preds = predictor.forecast(X_future)

    # 5 predictions, expect a 1D array of length 5
    assert preds.shape == (5,)

    # preds should follow roughly y = 2x + 5
    assert np.allclose(preds, 2 * X_future.ravel() + 5, atol=1e-9)
