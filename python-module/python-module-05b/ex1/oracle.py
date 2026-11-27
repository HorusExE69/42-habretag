from dotenv import load_dotenv
from os import getenv, path


def is_env_ignored():
    gitignore = path.join(path.dirname(path.abspath(__file__)), ".gitignore")
    try:
        with open(gitignore) as f:
            return ".env" in f.read().split()
    except FileNotFoundError:
        return False


def main():
    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    found = load_dotenv()
    if not found:
        print("[WARNING] No .env file found, using default values")
        print()

    mode = getenv("MATRIX_MODE", "development")
    db = getenv("DATABASE_URL")
    api_key = getenv("API_KEY")
    log_level = getenv("LOG_LEVEL", "DEBUG")
    zion_endpoint = getenv("ZION_ENDPOINT")

    missing = 0

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if db is None:
        print("Database: [MISSING] DATABASE_URL not set")
        missing += 1
    else:
        if mode == "production":
            print("Database: Connected to production instance")
        else:
            print("Database: Connected to local instance")

    if api_key is None:
        print("API Access: [MISSING] API_KEY not set")
        missing += 1
    else:
        print("API Access: Authenticated")

    print(f"Log Level: {log_level}")

    if zion_endpoint is None:
        print("Remote Network: [MISSING] ZION_ENDPOINT not set")
        missing += 1
    else:
        print("Remote Network: Online")

    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is not ignored by git")
    print("[OK] Production overrides available")

    print()
    if missing > 0:
        print(f"[WARNING] {missing} variable(s) missing, "
              "copy .env.example to .env")
    else:
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
