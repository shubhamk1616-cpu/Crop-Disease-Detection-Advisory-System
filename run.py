"""
One-Click Launcher Script for Crop Disease Detection & Advisory Web System
Runs FastAPI web application server on http://127.0.0.1:8000
"""

import uvicorn
import os
import sys

if __name__ == "__main__":
    print("================================================================")
    print(" Starting Crop Disease Detection & Advisory System Server...    ")
    print(" Access Web Interface at: http://127.0.0.1:8000                ")
    print(" Access OpenAPI API Docs at: http://127.0.0.1:8000/docs         ")
    print("================================================================")
    
    # Add root to sys.path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
