# Telegram Channel Redirect Bot

A simple yet effective Telegram bot built with Python that serves as a gateway to grow a channel community. The bot requires users to join a primary channel before providing them with a link to a secondary, service-providing channel.

---

## Core Features

-   **Forced Subscription:** Checks if a user is a member of a specified Telegram channel (`@firelikes`).
-   **Join Prompt:** If the user is not a member, it sends a message with a direct link to join the channel.
-   **Service Redirect:** If the user is a member, it provides them with a welcome message and a button to access the partner service channel (`@FREELIKEVISIT`).
-   **Built with Python:** Uses the popular `python-telegram-bot` library.

## How to Run

1.  **Install dependencies:** `pip install -r requirements.txt`
2.  **Configure:** Edit the `bot.py` file to set your `BOT_TOKEN`, `YOUR_CHANNEL_ID`, and `SERVICE_PROVIDER_CHANNEL`.
3.  **Run:** `python bot.py`

## Deployment

This bot is designed for 24/7 uptime by deploying it as a **Background Worker** on a cloud hosting service like [Render](https://render.com).
-   **Build Command:** `pip install -r requirements.txt`
-   **Start Command:** `python bot.py`
