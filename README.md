# GitHub Webhook Event Tracker

A complete system to capture GitHub repository events, store them in MongoDB, and display them in a real-time UI.

## Components
1. **webhook-repo**: Flask backend + HTML/JS Frontend.
2. **action-repo**: Target repository to trigger events.

## Prerequisites
- Python 3.x
- MongoDB (running locally on port 27017)

## Setup
1. **Install Dependencies**:
   ```bash
   cd webhook-repo
   pip install -r requirements.txt
   ```

2. **Run MongoDB**:
   Ensure your MongoDB instance is running.

3. **Start the Server**:
   ```bash
   python app.py
   ```
   The server will run on `http://localhost:5000`.

## Testing with Simulation
You can test the system without connecting to GitHub immediately:
```bash
python webhook-repo/simulate_webhook.py
```
Check `http://localhost:5000` to see the events appear.

## GitHub Integration
1. Use `ngrok http 5000` to expose your local server.
2. Configure a webhook in `action-repo` pointing to your ngrok URL (`/webhook`).
3. Select `application/json` as content type.
