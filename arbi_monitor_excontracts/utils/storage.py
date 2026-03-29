# utils/storage.py
import os, json, time
from typing import Dict, Iterable, Tuple, Any

def _ensure_dir(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def _record_key(rec: Dict[str, Any]) -> Tuple[str, str, str]:
    # уникальность: (exchange, symbol, network)
    return (
        (rec.get("exchange") or "").lower(),
        (rec.get("symbol") or "").upper(),
        (rec.get("network") or (rec.get("network_raw") or "")).lower(),
    )

def _load_jsonl_to_map(path: str) -> Dict[Tuple[str, str, str], Dict]:
    data: Dict[Tuple[str,str,str], Dict] = {}
    if not os.path.exists(path):
        return data
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                data[_record_key(rec)] = rec
            except Exception:
                continue
    return data

def save_records_jsonl(exchange: str, records: Iterable[Dict], out_dir: str = "output"):
    path = os.path.join(out_dir, exchange, "contracts.jsonl")
    _ensure_dir(path)

    existing = _load_jsonl_to_map(path)
    new_count = 0
    upd_count = 0
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    for rec in records:
        rec["exchange"] = exchange  # на всякий случай
        rec["updated_at"] = now
        key = _record_key(rec)
        prev = existing.get(key)
        if not prev:
            existing[key] = rec
            new_count += 1
        else:
            # обновим только изменившиеся поля
            changed = False
            for k, v in rec.items():
                if prev.get(k) != v:
                    prev[k] = v
                    changed = True
            if changed:
                upd_count += 1

    # перезаписываем файл заново (идемпотентно)
    with open(path, "w", encoding="utf-8") as f:
        for _, rec in existing.items():
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    return {"path": path, "new": new_count, "updated": upd_count, "total": len(existing)}
