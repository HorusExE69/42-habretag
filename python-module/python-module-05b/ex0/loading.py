import importlib


REAGENTS = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def check_dependencies():
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")

    missing = []
    for mod_name, description in REAGENTS.items():
        try:
            module = importlib.import_module(mod_name)
            version = getattr(module, "__version__", "unknown")
            print(f"[OK] {mod_name} ({version}) - {description}")
        except ImportError:
            print(f"[MISSING] {mod_name} - not installed")
            missing.append(mod_name)

    if missing:
        print()
        print("Missing reagents detected!")
        print("Install them with pip:")
        print("  pip install -r ex0/requirements.txt")
        print(f"  (or just: pip install {' '.join(missing)})")
        print()
        print("Or install them with Poetry:")
        print("  poetry install")
        print(f"  (or just: poetry add {' '.join(missing)})")

    return not missing


def show_pip_vs_poetry():
    print()
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")


def main():
    print()
    all_available = check_dependencies()
    show_pip_vs_poetry()
    print()
    if all_available:
        print("All reagents present and accounted for.")
    else:
        print("Some reagents are missing, the laboratory is not ready.")


if __name__ == "__main__":
    main()
