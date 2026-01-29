@echo off
echo Starting GitHub Webhook Tracker...
start http://localhost:5000
python webhook-repo/app.py
pause
