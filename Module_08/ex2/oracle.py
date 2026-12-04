import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ORACLE STATUS: python-dotenv is missing")
    print("Install it with: pip install -r requirements.txt")
    sys.exit(1)

KEYS: tuple[str, ...] = ("MATRIX_MODE", "DATABASE_URL", "API_KEY",
                         "LOG_LEVEL", "ZION_ENDPOINT")
MODES: tuple[str, ...] = ("development", "production")


def load_config() -> dict[str, str | None]:
    directory: str = os.path.dirname(os.path.abspath(__file__))
    load_dotenv(os.path.join(directory, ".env"))
    return {key: os.getenv(key) for key in KEYS}


def show_config(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {config['DATABASE_URL'] or 'missing'}")
    print(f"API Access: {'****' if config['API_KEY'] else 'missing'}")
    print(f"Log Level: {config['LOG_LEVEL'] or 'INFO'}")
    print(f"Zion Network: {config['ZION_ENDPOINT'] or 'missing'}")


def security_check(config: dict[str, str | None]) -> None:
    directory: str = os.path.dirname(os.path.abspath(__file__))
    print("Environment security check:")
    with open(__file__, encoding="utf-8") as file:
        source = file.read()
    secrets = [v for k in ("API_KEY", "DATABASE_URL") if (v := config[k])]
    if any(s in source for s in secrets):
        print("[KO] Hardcoded secrets detected")
    else:
        print("[OK] No hardcoded secrets detected")
    if os.path.exists(os.path.join(directory, ".env")):
        print("[OK] .env file found")
    else:
        print("[WARN] No .env file (using environment variables only)")
    try:
        with open(os.path.join(directory,
                               ".gitignore"), encoding="utf-8") as f:
            ignored = ".env" in f.read().split()
    except OSError:
        ignored = False
    print("[OK] .env is in .gitignore" if ignored
          else "[KO] .env is NOT in .gitignore")


if __name__ == "__main__":
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    config = load_config()
    show_config(config)
    print()
    security_check(config)
    print()
    print("The Oracle sees all configurations.")
