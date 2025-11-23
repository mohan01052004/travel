"""
Run script for the FastAPI backend server.
This script should be run from the project root directory.
"""
import sys
import os
from pathlib import Path

# Ensure we're in the project root directory
project_root = Path(__file__).parent.parent
os.chdir(project_root)

# Add project root to Python path
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=[str(project_root)]
    )

