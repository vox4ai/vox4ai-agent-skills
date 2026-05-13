#!/usr/bin/env python3
"""List available TTS engines."""
import subprocess, sys

def main():
    result = subprocess.run(["vox4ai", "list"], capture_output=False)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()