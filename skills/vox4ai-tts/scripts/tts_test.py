#!/usr/bin/env python3
"""Test TTS engine connection."""
import subprocess, sys

def main():
    args = ["vox4ai", "test"] + sys.argv[1:]
    result = subprocess.run(args, capture_output=False)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()