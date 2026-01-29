# Action Repo

This repository is used to trigger events for the Webhook Event Tracker.

## Setup
1. Go to `Settings` -> `Webhooks`.
2. Click `Add webhook`.
3. Payload URL: `http://<your-server-ip-or-ngrok>/webhook`
4. Content type: `application/json`
5. Select individual events: `Push` and `Pull requests`.
6. Add webhook.

## How to Trigger Events
- **Push**: Make a change, commit, and push.
- **Pull Request**: Create a branch, push it, and open a PR.
- **Merge**: Merge an open PR.
