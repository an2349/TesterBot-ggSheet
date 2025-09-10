import logging
from telegram.ext import Updater
from cauHinh import BOT_TOKEN
import botTele
import nhacNho

def main():
    # Bật logging giống server
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[logging.StreamHandler()]
    )

    logging.info("nhin cc")

    # Khởi tạo bot
    updater = Updater(BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    # Đăng ký lệnh và lịch nhắc
    botTele.dangKyLenh(dispatcher)
    nhacNho.batLich(updater.bot)

    # Bắt đầu chạy
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()

