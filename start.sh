#!/bin/bash
cd "$(dirname "$0")"
export PORT=8087
./venv/bin/python3 app.py
