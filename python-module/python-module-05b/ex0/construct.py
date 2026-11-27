import sys
import os
import site


def is_venv():
    return sys.prefix != sys.base_prefix


def get_venv_name():
    if not is_venv():
        return None
    return os.path.basename(sys.prefix)


def show_outside():
    print("LABORATORY STATUS: You are working in the open")
    print()
    print("Current Python:", sys.executable)
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print()
    print("Global reagent path:")
    print(site.getsitepackages()[0])
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate  # On Windows")
    print()
    print("Then run this program again.")


def show_inside():
    print("LABORATORY STATUS: The laboratory is sealed")
    print()
    print("Current Python:", sys.executable)
    print("Virtual Environment:", get_venv_name())
    print("Environment Path:", sys.prefix)
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    print("Reagent installation path:")
    print(site.getsitepackages()[0])
    print("Global installation (untouched):", sys.base_prefix)


def main():
    print()
    if is_venv():
        show_inside()
    else:
        show_outside()


if __name__ == "__main__":
    main()
