import pandas as pd

from strategy.backtest import fees_in_band, impermanent_loss


def test_fees_accrue_only_inside_the_band():
    frame = pd.DataFrame(
        {
            "time": [1, 2, 3, 4],
            "price": [10.0, 10.0, 10.0, 20.0],
            "volume": [10.0, 10.0, 10.0, 10.0],
        }
    )
    # mean is 12.5; a 20% band is [10, 15]
    result = fees_in_band(frame, width=0.2, fee_rate=0.003)
    assert list(result["fees"]) == [0.03, 0.03, 0.03, 0.0]


def test_no_loss_when_price_is_unchanged():
    loss = impermanent_loss(100.0, pd.Series([100.0]))
    assert abs(float(loss.iloc[0])) < 1e-12
