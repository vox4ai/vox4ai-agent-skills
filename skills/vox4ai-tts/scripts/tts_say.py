#!/usr/bin/env python3
"""Say text aloud using vox4ai."""
import subprocess, sys

def main():
    args = ["vox4ai", "say"] + sys.argv[1:]
    result = subprocess.run(args, capture_output=False)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()