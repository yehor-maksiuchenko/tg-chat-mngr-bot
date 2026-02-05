import logging
from telegram import Update
from telegram.ext import filters, MessageHandler, ApplicationBuilder, CommandHandler, ContextTypes
from telegram.error import BadRequest
from telegram.constants import ParseMode


from config import BOT_TOKEN
from msgParser import get_message, get_all_help_messages

# Logging formatting
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Command-functions

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=get_message("misc.welcome"))
    await context.bot.send_message(chat_id=update.effective_chat.id, text=get_message("help.commands.help"))

async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    target_user = None
    issuer = update.effective_user
    issuer_member = await context.bot.get_chat_member(chat_id, issuer.id)

    # Ban a user by replying to their message
    if update.message.reply_to_message:
        target_user = update.message.reply_to_message.from_user

    elif context.args:
        arg = context.args[0]

        # Ban a user by ID
        if arg.isdigit():
            target_user = int(arg)

         # Ban a user by their username
        if arg.startswith('@'):
            try:
                member = await context.bot.get_chat_member(chat_id, arg)
                target_user = member.user
            except BadRequest:
                await update.message.reply_text(text=get_message("ban.usr_not_found"))
                return
    else:
        await update.message.reply_text(text=get_message("ban.invalid_usr_ref"))

    user_id = target_user.id if hasattr(target_user, "id") else target_user

    try:
        if issuer_member.status not in ['administrator', 'creator']:
            await update.message.reply_text(text=get_message("ban.admin_check_fail"))
            return
        
        await context.bot.banChatMember(chat_id, user_id, until_date=None, revoke_messages=True)
        await update.message.reply_text(text=get_message("ban.success").format(user=target_user.full_name if hasattr(target_user, "full_name") else user_id))
    except BadRequest as e:
        await update.message.reply_text(text=get_message("ban.failure"))

async def unban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    target_user = None

    # Unban a user by replying to their message
    if update.message.reply_to_message:
        target_user = update.message.reply_to_message.from_user

    elif context.args:
        arg = context.args[0]

        # Unban a user by ID
        if arg.isdigit():
            target_user = int(arg)

         # Unban a user by their username
        if arg.startswith('@'):
            try:
                member = await context.bot.get_chat_member(chat_id, arg)
                target_user = member.user
            except BadRequest:
                await update.message.reply_text(text=get_message("unban.usr_not_found"))
                return
    else:
        await update.message.reply_text(text=get_message("unban.invalid_usr_ref"))

    user_id = target_user.id if hasattr(target_user, "id") else target_user

    try:
        if member.status not in ['administrator', 'creator']:
            await update.message.reply_text(text=get_message("unban.admin_check_fail"))
            return
        
        await context.bot.unbanChatMember(chat_id, user_id, only_if_banned=True)
        await update.message.reply_text(text=get_message("unban.success").format(user=target_user.full_name if hasattr(target_user, "full_name") else user_id))
    except BadRequest as e:
        await update.message.reply_text(text=get_message("unban.failure"))

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        cmd = context.args[0].lower()
        if get_message("help.commands." + cmd):
            await update.message.reply_text(text=get_message("help.commands." + cmd))
        else:
            await update.message.reply_text(text=get_message("help.cmd_name_unrecognized"))
        return
    else:
        await update.message.reply_text(text=get_all_help_messages())

# Handlers setup
if __name__ == '__main__':
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    startHandler = CommandHandler('start', start)
    banHandler = CommandHandler('ban', ban)
    unbanHandler = CommandHandler('unban', unban)
    helpHandler = CommandHandler('help', help_command)

    application.add_handler(startHandler)
    application.add_handler(banHandler)
    application.add_handler(unbanHandler)
    application.add_handler(helpHandler)

    application.run_polling()