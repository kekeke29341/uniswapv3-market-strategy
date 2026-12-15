"""Uniswap v3 subgraph queries. Nothing runs on import."""

from __future__ import annotations

import os

import requests

DEFAULT_URL = "https://api.thegraph.com/subgraphs/name/uniswap/uniswap-v3"

POOLS = """
{
  pools(first: 5, orderBy: volumeUSD, orderDirection: desc) {
    id
    token0 { symbol }
    token1 { symbol }
    feeTier
    liquidity
    volumeUSD
  }
}
"""


def top_pools(url: str | None = None) -> list[dict]:
    endpoint = url or os.environ.get("UNISWAP_SUBGRAPH_URL", DEFAULT_URL)
    response = requests.post(endpoint, json={"query": POOLS}, timeout=30)
    response.raise_for_status()
    return response.json().get("data", {}).get("pools", [])
