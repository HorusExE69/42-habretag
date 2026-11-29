import sys
import importlib

def check_dependencies() :
    print("LOADING STATUS: Loading programs...")
    print()
    print("Checking dependencies:")

    all_available = True

    REQUIRED = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
    }
    
    missing = []
    for name, desc in REQUIRED.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {desc}")
        except ImportError:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)

    if missing:
        print("\nMissing dependencies detected!")
        print("Install using pip:")
        print("pip install -r requirements.txt")
        print("\nOr install using Poetry:")
        print("poetry install")
        return False

    return True


def detect_manager():
    if "pypoetry" in sys.prefix:
        return "Poetry"
    if sys.prefix != sys.base_prefix:
        return "pip (virtual environment)"
    return "pip (global environment)"

def show_pip_vs_poetry():
    print("Package manager comparison:")
    print(f"Running with: {detect_manager()}")
    print(f"Environment: {sys.prefix}")
    print("pip    -> requirements.txt, installs into the active environment,")
    print("          versions are not locked")
    print("Poetry -> pyproject.toml, creates its own virtual environment,")
    print("          exact versions locked in poetry.lock")


def main() :
    if not check_dependencies() :
        return

    print()
    show_pip_vs_poetry()
    print()

    np = importlib.import_module("numpy")
    pd = importlib.import_module("pandas")

    print("Analyzing Matrix data...")
    rng = np.random.default_rng(42)
    signal = rng.normal(0, 1, 1000)
    df = pd.DataFrame({"signal": signal})
    print(f"Processing {len(df)} data points...")
    df["smoothed"] = df["signal"].rolling(50).mean()

    matplotlib = importlib.import_module("matplotlib")
    matplotlib.use("Agg")
    plt = importlib.import_module("matplotlib.pyplot")

    print("Generating visualization...")
    plt.plot(df["signal"], label="Raw signal", alpha=0.4)
    plt.plot(df["smoothed"], label="Smoothed")
    plt.title("Matrix data analysis")
    plt.legend()
    plt.savefig("matrix_analysis.png")
    plt.close()

    print()
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__" :
    main()