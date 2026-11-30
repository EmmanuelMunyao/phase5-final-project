
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = Path(
    os.getenv(
        "DATA_FILE",
        BASE_DIR / "data" / "dudu.json",
    )
)

raw_callout = os.getenv("CALLOUT_FEE_KSH", "500")

try:
    CALLOUT_FEE_KSH = int(raw_callout)
except ValueError as error:
    raise RuntimeError(
        f"CALLOUT_FEE_KSH must be whole shillings: {raw_callout}"
    ) from error

if str(CALLOUT_FEE_KSH) != raw_callout.strip():
    raise RuntimeError(
        f"CALLOUT_FEE_KSH must be whole shillings: {raw_callout}"
    )
