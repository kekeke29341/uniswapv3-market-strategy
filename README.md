# Uniswap v3 のレンジ手数料

価格と出来高の列から、レンジ内にいる間だけ手数料を積む関数です。オンチェーンへは出しません。流動性供給のスクリプトは環境変数が揃ったときだけ動きます。

## 構成

```
strategy/backtest.py                 固定幅と、ボラティリティ幅
strategy/graph.py                    サブグラフのプール一覧
strategy/__main__.py                 CSV の手数料合計
provide_liquidity.js                 mint。ファイルを読み込んだだけでは送らない
provide_liquidity_dynamic.js         幅を価格から決める版。価格関数はプレースホルダ
tests/
```

`save_to_db.py` はプール一覧を Postgres に書きます。接続先は環境変数です。

| 変数 | 意味 |
|---|---|
| `PGHOST` `PGPORT` `PGDATABASE` `PGUSER` `PGPASSWORD` | データベース |
| `INFURA_URL` `PRIVATE_KEY` `UNISWAP_POOL_ADDRESS` | 送信用 |
| `TOKEN0_ADDRESS` `TOKEN1_ADDRESS` `LOWER_TICK` `UPPER_TICK` `LIQUIDITY_AMOUNT` | mint の引数 |

`UniswapV3PoolABI.json` は同梱していません。mint を使う前にプールの ABI をその名前で置いてください。

## 使い方

```bash
pip install -r requirements.txt
pytest
python -m strategy tape.csv
python -m strategy tape.csv --mode vol
```

`tape.csv` の列は `time`, `price`, `volume` です。

```bash
python save_to_db.py
node provide_liquidity.js
```
