#!/bin/bash

# Run Python script to generate the site
python3 src/main.py

# Start server inside the public directory
cd public
python3 -m http.server 8888
