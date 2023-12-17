#!/usr/bin/env python3
"""Run all tests"""

import sys
import subprocess

def run_test(script_name):
    """Run a test script"""
    print(f"\n{'='*50}")
    print(f"Running {script_name}...")
    print('='*50)
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"{script_name} timed out")
        return False
    except Exception as e:
        print(f"Error running {script_name}: {e}")
        return False

def main():
    print("CANEVision Test Suite")
    print("="*50)
    
    tests = [
        "test_sensors.py",
        "test_motor.py",
        "evaluate_network.py"
    ]
    
    results = {}
    for test in tests:
        results[test] = run_test(test)
    
    print("\n" + "="*50)
    print("Test Results Summary")
    print("="*50)
    
    for test, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"{test}: {status}")
    
    all_passed = all(results.values())
    if all_passed:
        print("\nAll tests passed!")
        return 0
    else:
        print("\nSome tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())

