@echo off
echo Starting CI pipeline...

pip install -r requirements.txt

python scripts/build.py