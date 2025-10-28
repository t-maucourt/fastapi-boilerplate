#!/bin/bash

if [ -z "$1" ]; then
  echo "Usage: $0 <project_name>"
  exit 1
fi

PROJECT_NAME=$1
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

uv init .
rm main.py

# Create core directories
mkdir -p src
mkdir -p tests

# Create src subdirectories and __init__.py files
mkdir -p src/dependencies && touch src/dependencies/__init__.py && touch src/dependencies/headers.py
mkdir -p src/external && touch src/external/__init__.py
mkdir -p src/models && touch src/models/__init__.py && touch src/models/item.py
mkdir -p src/repository && touch src/repository/__init__.py && touch src/repository/item.py
mkdir -p src/utils && touch src/utils/__init__.py
mkdir -p src/v1 && touch src/v1/__init__.py
mkdir -p src/v1/item && touch src/v1/item/__init__.py && touch src/v1/item/item.py
mkdir -p src/v1/item/models && touch src/v1/item/models/__init__.py && touch src/v1/item/models/req.py && touch src/v1/item/models/resp.py
mkdir -p src/v1/item/services && touch src/v1/item/services/__init__.py && touch src/v1/item/services/item.py

# Create tests subdirectories and __init__.py files
mkdir -p tests/v1/item/services && touch tests/v1/item/services/__init__.py

echo "FastAPI project '$PROJECT_NAME' created with specified folder structure."
