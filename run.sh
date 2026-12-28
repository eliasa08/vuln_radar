#!/usr/bin/env bash
set -e
python3 radar.py
python3 -m http.server 8000 --bind 127.0.0.1 -d web
