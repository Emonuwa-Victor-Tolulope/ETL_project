import sys
import os

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.main import main

#Execute pipeline only when ran directly
if __name__ == "__main__":
    main()