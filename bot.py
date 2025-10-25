from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- All Your Details (Now Complete) ---

# Your Bot Token
BOT_TOKEN = "8467092466:AAEI3z7fZbSNvfSvPS2JVcRYyXAHlEz3jfQ"

# Your Telegram Channel (which users must join)
YOUR_CHANNEL_ID = "@firelikes" 

# The Channel You Are Redirecting Users To
SERVICE_PROVIDER_CHANNEL = "@FREELIKEVISIT" 

# --- Bot Functions (No edits needed) ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Checks channel membership and welcomes the user."""
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=YOUR_CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            # User is in the channel, so send them the redirect message.
            await send_redirect_message(update)
        else:
            # User is not in the channel, so prompt them to join.
            await send_join_channel_prompt(update)
    except Exception as e:
        await send_join_channel_prompt(update)
        print(f"Error checking membership: {e}. Is the bot an admin in your channel?")

async def send_join_channel_prompt(update: Update):
    """Sends a message with a button to join YOUR channel."""
    keyboard = [[InlineKeyboardButton("1. Join Our Channel First", url=f"https://t.me/{YOUR_CHANNEL_ID.lstrip('@')}")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "❌ **Access Denied**\n\nYou must join our channel to use this bot. Please complete Step 1 and then type /start again.",
        reply_markup=reply_markup
    )

async def send_redirect_message(update: Update):
    """Sends the user the link to the service provider's channel."""
    keyboard = [[InlineKeyboardButton("2. Go to Likes Service Channel", url=f"https://t.me/{SERVICE_PROVIDER_CHANNEL.lstrip('@')}")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "✅ **Welcome!**\n\nTo get your Free Fire likes, please proceed to our partner channel. They provide the service directly.\n\n"
        "Click the button below to go there now!",
        reply_markup=reply_markup
    )

async def handle_any_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles any text message by re-running the start logic."""
    # This ensures that if a user types anything, they get the correct prompt.
    await start(update, context)


def main():
    """Starts the bot."""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # The bot will respond to the /start command and any other text message.
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_any_message))
    
    print("Redirect bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
