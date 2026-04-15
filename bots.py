from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from config import TOKEN
from utils.verse import get_random_verse
from utils.search import search_verse

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
እንኳን ወደ የአማርኛ መጽሐፍ ቅዱስ ቦት በደህና መጡ 🙏

Commands:
/verse - random verse
/search word - search verse
/daily - daily verse
/help - help
"""

    await update.message.reply_text(text)


async def verse(update: Update, context: ContextTypes.DEFAULT_TYPE):

    v = get_random_verse()

    await update.message.reply_text(v)


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text("Example: /search ፍቅር")
        return

    word = context.args[0]

    result = search_verse(word)

    await update.message.reply_text(result)


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
Commands:

/verse - random Bible verse
/search word - search Bible
/daily - daily verse
"""

    await update.message.reply_text(text)


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("verse", verse))
app.add_handler(CommandHandler("search", search))
app.add_handler(CommandHandler("help", help))

print("Bot running...")

app.run_polling()