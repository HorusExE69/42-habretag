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
	print("Outside the Matrix")
	print("MATRIX STATUS: You're still plugged in")
	print("Current Python:", sys.executable)
	print("Virtual Environment: None detected")
	print("WARNING: You're in the global environment!")
	print("The machines can see everything you install.")
	print("To enter the construct, run:")
	print("python -m venv matrix_env")
	print("source matrix_env/bin/activate # On Unix")
	print("matrix_env\\Scripts\\activate # On Windows")
	print("Then run this program again.")


def show_inside():
	print("Inside the Construct")
	print("MATRIX STATUS: Welcome to the construct")
	print("Current Python:", sys.executable)
	print("Virtual Environment:", get_venv_name())
	print("Environment Path:", sys.prefix)
	print("SUCCESS: You're in an isolated environment!")
	print("Safe to install packages without affecting")
	print("the global system.")
	print("Package installation path:")
	print(site.getsitepackages()[0])


def main():
	if is_venv():
		show_inside()
	else:
		show_outside()


if __name__ == "__main__":
	main()
