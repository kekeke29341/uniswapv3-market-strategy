# Uniswap v3 流動性供給の試作

価格が狭いレンジにある間だけ手数料を得る、という仮定のバックテストと、ethers.js で流動性を出すためのスクリプトです。オンチェーンで動くマーケットメイク戦略そのものではありません。

## 構成

| ファイル | 役割 |
|---|---|
| `fetch_uniswap_data.py` | The Graph などから価格系列を取る |
| `backtest.py` | `uniswap_v3_prices.csv`（列: `time`, `price`, `volume`）で、平均の ±1% にいる間の手数料を 0.3% として累積する |
| `backtes_advanced.py` | 上のバックテストの別バージョン（ファイル名の綴りは歴史的なものです） |
| `save_to_db.py` | 取得結果を DB に書く。接続情報はプレースホルダ |
| `provide_liquidity.js` | 固定レンジで流動性を供給する |
| `provide_liquidity_dynamic.js` | レンジを動かす版 |

`uniswap_v3_prices.csv` はリポジトリにありません。`backtest.py` を動かす前に `fetch_uniswap_data.py` で作ってください。

## 動かし方

```bash
pip install web3 pandas numpy matplotlib requests
npm install ethers axios dotenv
python backtest.py
```

秘密鍵は `.env` に置き、コミットしないでください。
