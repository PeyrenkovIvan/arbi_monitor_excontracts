# utils/chains.py
from typing import Optional

ALIASES = {
    # EVM
    "ETH": "ethereum", "ERC20": "ethereum", "ETHEREUM": "ethereum",
    "BEP20": "bsc", "BSC": "bsc", "BINANCE SMART CHAIN": "bsc",
    "POLYGON": "polygon", "MATIC": "polygon",
    "ARBITRUM": "arbitrum", "ARBITRUM ONE": "arbitrum",
    "OPTIMISM": "optimism",
    "AVAXC": "avalanche", "AVALANCHE C-CHAIN": "avalanche", "AVALANCHE": "avalanche",
    "FANTOM": "fantom", "FTM": "fantom",
    "GNOSIS": "gnosis", "XDAI": "gnosis",
    "CRONOS": "cronos",
    "KLAYTN": "klaytn",
    "BASE": "base",
    "OKTC": "oktc", "OKEXCHAIN": "oktc", "OKX CHAIN": "oktc",
    "LINEA": "linea",
    "SCROLL": "scroll",
    "ZKSYNC ERA": "zksync_era", "ZKSYNC": "zksync_era",

    # non-EVM
    "TRC20": "tron", "TRON": "tron",
    "SPL": "solana", "SOLANA": "solana",
    "TON": "ton",
    "HEDERA": "hedera",
    "APTOS": "aptos",
    "SUI": "sui",
    "NEAR": "near",
    "ALGORAND": "algorand",
    "TEZOS": "tezos",
}

def normalize(chain_name: Optional[str]) -> Optional[str]:
    if not chain_name:
        return None
    key = chain_name.strip().upper().replace("(MAINNET)", "").strip()
    return ALIASES.get(key, key.lower())
