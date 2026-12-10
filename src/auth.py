def authenticate_user(username: str, pin: str) -> bool:
    return bool(username and username.strip() and len(pin) == 4 and pin.isdigit())
