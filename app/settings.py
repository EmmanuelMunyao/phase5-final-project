
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


def load_settings():
    app_env = os.getenv("APP_ENV", "development")

    data_file = os.getenv(
        "DATA_FILE",
        str(BASE_DIR / "data" / "dudu.json"),
    )

    raw_fee = os.getenv("CALLOUT_FEE_KSH", "500")

    try:
        fee = int(raw_fee)
    except ValueError as error:
        raise RuntimeError(
            f"CALLOUT_FEE_KSH must be whole shillings: {raw_fee}"
        ) from error

    if str(fee) != raw_fee.strip() and not (
        raw_fee.strip().startswith("+")
        and str(fee) == raw_fee.strip()[1:]
    ):
        raise RuntimeError(
            f"CALLOUT_FEE_KSH must be whole shillings: {raw_fee}"
        )

    return {
        "APP_ENV": app_env,
        "DATA_FILE": Path(data_file),
        "CALLOUT_FEE_KSH": fee,
    }
