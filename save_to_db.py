"""Store the top Uniswap v3 pools in Postgres. Runs only as a script."""

from __future__ import annotations

import os

import psycopg2

from strategy.graph import top_pools


def main() -> None:
    pools = top_pools()
    with psycopg2.connect(
        host=os.environ.get("PGHOST", "localhost"),
        port=os.environ.get("PGPORT", "5432"),
        dbname=os.environ["PGDATABASE"],
        user=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
    ) as conn:
        with conn.cursor() as cur:
            for pool in pools:
                cur.execute(
                    """
                    INSERT INTO pools (id, token0, token1, feeTier, liquidity, volumeUSD)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (id) DO UPDATE
                    SET liquidity = EXCLUDED.liquidity,
                        volumeUSD = EXCLUDED.volumeUSD
                    """,
                    (
                        pool["id"],
                        pool["token0"]["symbol"],
                        pool["token1"]["symbol"],
                        pool["feeTier"],
                        pool["liquidity"],
                        pool["volumeUSD"],
                    ),
                )
        conn.commit()
    print(f"upserted {len(pools)} pools")


if __name__ == "__main__":
    main()
