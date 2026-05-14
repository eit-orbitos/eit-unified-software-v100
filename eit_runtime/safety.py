from .constants import REALITY_BOUNDARY, NO_OVERCLAIM, FINAL_REDBOOK_LOCK

BLOCKED_TERMS = [
    "FLASH_FIRMWARE",
    "MASS_ERASE",
    "PRIVATE_KEY",
    "LIVE_DEPLOYMENT",
    "REAL_WORLD_CONTROL",
    "GPS_TRACKING",
    "TELECOM_CONTROL",
    "FLIGHT_CONTROL",
    "SURVEILLANCE",
    "N500_UNLOCK",
]

REQUIRED_HEADER_KEYS = {
    "REALITY_BOUNDARY": REALITY_BOUNDARY,
    "NO_OVERCLAIM": NO_OVERCLAIM,
    "FINAL_REDBOOK_LOCK": FINAL_REDBOOK_LOCK,
}

def safety_scan(program_text: str) -> tuple[bool, list[str]]:
    errors = []
    upper = program_text.upper()
    for term in BLOCKED_TERMS:
        if term in upper:
            errors.append(f"Blocked unsafe term found: {term}")

    for key, expected in REQUIRED_HEADER_KEYS.items():
        wanted = f"{key}: {expected}"
        if wanted not in program_text:
            errors.append(f"Missing required header: {wanted}")

    return (len(errors) == 0), errors
