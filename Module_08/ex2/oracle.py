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


def security_check(config: dict[str, str | None]) -> None:
    print("Environment security check:")
    with open(__file__, encoding="utf-8") as file:
        source = file.read()
    secrets = [v for k in ("API_KEY", "DATABASE_URL") if (v := config[k])]
    if any(s in source for s in secrets):
        print("[KO] Hardcoded secrets detected")
    else:
        print("[OK] No hardcoded secrets detected")
    if os.path.exists(".env"):
        print("[OK] .env file found")
    else:
        print("[WARN] No .env file (using environment variables only)")
    try:
        with open(".gitignore", encoding="utf-8") as file:
            ignored = ".env" in file.read().split()
    except OSError:
        ignored = False
    print("[OK] .env is in .gitignore" if ignored
          else "[KO] .env is NOT in .gitignore")


def check_dependencies() -> bool:
    dependencies: dict[str, str] = {"python-dotenv": ".env key value pair"}
    for pkg, desc in dependencies.items():
        try:
            meta = metadata(pkg)
            pkg_name = meta["Name"]
            pkg_version = version(pkg)
            print(f"[OK] {pkg_name} {pkg_version} - {desc}")
        except PackageNotFoundError as e:
            print(f"[ERROR] missing: {e}")
            return False
    return True


if __name__ == "__main__":
    if check_dependencies():
        print()
        print("Configuration loaded:")
        print(f"Mode: {config['MATRIX_MODE']}")
        print("Database: " + ("Connected" if config["DATABASE_URL"]
                              else "Not configured"))
        print("API Access: " + ("Authenticated" if config["API_KEY"]
                                else "Missing"))
        print(f"Log Level: {config['LOG_LEVEL']}")
        print("Zion Network: " + ("Online" if config["ZION_ENDPOINT"]
                                  else "Offline"))
        print()
        security_check(config)
        print()
        print("The Oracle sees all configurations.")
    else:
        print("Missing dependency, use pip install -r requierement")
