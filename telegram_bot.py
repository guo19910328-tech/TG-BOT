import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

# 从环境变量读取（部署时在 Render 面板配置）
TOKEN = os.getenv("TOKEN")
WEBSITE_URL = os.getenv("WEBSITE_URL", "https://example.com")
ASSISTANT_TG = os.getenv("ASSISTANT_TG", "@your_assistant")

def start(update: Update, context: CallbackContext):
    msg = (
        "欢迎来到我们的服务！\n\n"
        f"👉 访问网站：[点击这里]({WEBSITE_URL})\n\n"
        f"🧑‍💻 助理：{ASSISTANT_TG}"
    )
    update.message.reply_text(msg, parse_mode='Markdown')

def main():
    if not TOKEN:
        raise RuntimeError("缺少 TOKEN 环境变量！")
    updater = Updater(token=TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    updater.start_polling()   # 长轮询，无需公网回调
    updater.idle()

if __name__ == "__main__":
    main()
