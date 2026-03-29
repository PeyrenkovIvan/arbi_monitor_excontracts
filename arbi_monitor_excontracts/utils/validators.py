# utils/validators.py
import re
from typing import Optional
from .chains import normalize

_RE_EVM = re.compile(r"^0x[0-9a-fA-F]{40}$")
_RE_TRON = re.compile(r"^T[1-9A-HJ-NP-Za-km-z]{33}$")  # base58 с 'T' префиксом
_BASE58_ALPHABET = set("123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")

def _is_base58(s: str) -> bool:
    return bool(s) and all(ch in _BASE58_ALPHABET for ch in s)

def _is_solana(addr: str) -> bool:
    return 32 <= len(addr) <= 44 and _is_base58(addr)

def _is_aptos_sui(addr: str) -> bool:
    return bool(re.fullmatch(r"^0x[0-9a-fA-F]{1,64}$", addr or ""))

def _is_hedera(addr: str) -> bool:
    return bool(re.fullmatch(r"^\d+\.\d+\.\d+$", addr or ""))

def validate_address(network: Optional[str], addr: Optional[str]) -> str:
    """
    Возвращает: 'ok' | 'empty' | 'suspect'
    - ok      — формат подходит к сети
    - empty   — пусто
    - suspect — что-то не сходится/неизв. сеть/нестандарт
    """
    if not addr or not str(addr).strip():
        return "empty"
    addr = str(addr).strip()
    net = normalize(network)

    evm_like = {
        "ethereum","bsc","polygon","arbitrum","optimism","avalanche","fantom",
        "gnosis","cronos","klaytn","base","oktc","linea","scroll","zksync_era"
    }

    if net in evm_like:
        return "ok" if _RE_EVM.fullmatch(addr) else "suspect"
    if net == "tron":
        return "ok" if _RE_TRON.fullmatch(addr) else "suspect"
    if net == "solana":
        return "ok" if _is_solana(addr) else "suspect"
    if net in {"aptos", "sui"}:
        return "ok" if _is_aptos_sui(addr) else "suspect"
    if net == "hedera":
        return "ok" if _is_hedera(addr) else "suspect"
    if net == "ton":
        return "ok" if addr.startswith(("EQ", "UQ")) and len(addr) >= 48 else "suspect"

    return "suspect"
