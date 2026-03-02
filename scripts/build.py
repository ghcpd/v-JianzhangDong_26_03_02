import subprocess
import sys

def run_tests():
    print("Running tests...")
    subprocess.check_call(["pytest"])

if __name__ == "__main__":
    run_tests()