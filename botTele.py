from telegram.ext import CommandHandler, Updater
from cauHinh import BOT_TOKEN, NGUOI_DUNG, CHAT_ID
import re
import bangTinh

def send_reply(update, text):
    if update.message:
        update.message.reply_text(text, parse_mode="MarkdownV2")
    elif update.effective_chat:
        update.effective_chat.send_message(text, parse_mode="MarkdownV2")

def send_message_retry(bot, text, max_retry=5, delay=5):
    for attempt in range(1, max_retry + 1):
        try:
            bot.send_message(chat_id=CHAT_ID, text=text, parse_mode="MarkdownV2")
            return True
        except Exception as e:
            print(f"[ERROR] send_message thất bại (lần {attempt}): {e}")
            # Nếu mất mạng hoặc lỗi tạm thời → chờ và retry
            if "Flood control exceeded" in str(e):
                wait_time = int(re.search(r"\d+", str(e)).group()) + 1
                print(f"[INFO] Chờ {wait_time}s do flood control")
                time.sleep(wait_time)
            elif isinstance(e, (socket.gaierror, ConnectionError)):
                print(f"[INFO] Mất mạng, chờ {delay}s...")
                time.sleep(delay)
            else:
                # Lỗi khác → không retry
                break
    print("[WARNING] Không gửi được tin nhắn sau nhiều lần retry")
    return False


from cauHinh import NGUOI_DUNG

def xong(update, context):
    userId = (update.message.from_user.id if update.message else None) or update.effective_user.id
    args = context.args

    if not args:
        send_reply(update, "Thiếu id. Ví dụ: /xong 9")
        return

    bugId = args[0]
    if userId not in NGUOI_DUNG:
        send_reply(update, "Bạn chưa được gán vai trò.")
        return

    vaiTro, ten = NGUOI_DUNG[userId]
    dongIdx, dong = bangTinh.timBugTheoId(bugId)

    if not dong:
        send_reply(update, f"Không tìm thấy Id'{bugId}'")
        return

    if vaiTro == "BE":
        bangTinh.capNhatTrangThai(dongIdx, "Status BE", "Hoàn thành")
    elif vaiTro == "FE":
        bangTinh.capNhatTrangThai(dongIdx, "Status FE", "Hoàn thành")
    elif vaiTro == "Tester":
        bangTinh.capNhatTrangThai(dongIdx, "Status Test", "Hoàn thành")

    # Escape MarkdownV2
    bugId_esc = escape_markdown(bugId)
    chucNang_esc = escape_markdown(dong.get("Chức năng", ""))
    vaiTro_esc = escape_markdown(vaiTro)
    ten_esc = escape_markdown(ten)
    tester_mention = mention_user(dong.get("Test",""), NGUOI_DUNG)

    msg = f"ID '{bugId_esc}' \\({chucNang_esc}\\) đã được {ten_esc} \\({vaiTro_esc}\\) Hoàn thành \n{tester_mention}"

    send_reply(update, msg)
def dangLam(update, context):
    userId = (update.message.from_user.id if update.message else None) or update.effective_user.id
    args = context.args

    if not args:
        send_reply(update, "Thiếu id. Ví dụ: /xong 9")
        return

    bugId = args[0]
    if userId not in NGUOI_DUNG:
        send_reply(update, "Bạn chưa được gán vai trò.")
        return

    vaiTro, ten = NGUOI_DUNG[userId]
    dongIdx, dong = bangTinh.timBugTheoId(bugId)

    if not dong:
        send_reply(update, f"Không tìm thấy Id'{bugId}'")
        return

    if vaiTro == "BE":
        bangTinh.capNhatTrangThai(dongIdx, "Status BE", "Đang làm")
    elif vaiTro == "FE":
        bangTinh.capNhatTrangThai(dongIdx, "Status FE", "Đang làm")
    elif vaiTro == "Tester":
        bangTinh.capNhatTrangThai(dongIdx, "Status Test", "Đang làm")

    # Escape MarkdownV2
    bugId_esc = escape_markdown(bugId)
    chucNang_esc = escape_markdown(dong.get("Chức năng", ""))
    vaiTro_esc = escape_markdown(vaiTro)
    ten_esc = escape_markdown(ten)
    tester_mention = mention_user(dong.get("Test",""), NGUOI_DUNG)

    msg = f"ID '{bugId_esc}' \\({chucNang_esc}\\) đang được làm bởi {ten_esc} \\({vaiTro_esc}\\)"

    send_reply(update, msg)
def dangTest(update, context):
    userId = (update.message.from_user.id if update.message else None) or update.effective_user.id
    args = context.args

    if not args:
        send_reply(update, "Thiếu id. Ví dụ: /xong 9")
        return

    bugId = args[0]
    if userId not in NGUOI_DUNG:
        send_reply(update, "Bạn chưa được gán vai trò.")
        return

    vaiTro, ten = NGUOI_DUNG[userId]
    dongIdx, dong = bangTinh.timBugTheoId(bugId)

    if not dong:
        send_reply(update, f"Không tìm thấy Id'{bugId}'")
        return

    if vaiTro == "BE":
        bangTinh.capNhatTrangThai(dongIdx, "Status BE", "Đang test")
    elif vaiTro == "FE":
        bangTinh.capNhatTrangThai(dongIdx, "Status FE", "Đang test")
    elif vaiTro == "Tester":
        bangTinh.capNhatTrangThai(dongIdx, "Status Test", "Đang test")

    # Escape MarkdownV2
    bugId_esc = escape_markdown(bugId)
    chucNang_esc = escape_markdown(dong.get("Chức năng", ""))
    vaiTro_esc = escape_markdown(vaiTro)
    ten_esc = escape_markdown(ten)
    tester_mention = mention_user(dong.get("Test",""), NGUOI_DUNG)

    msg = f"ID '{bugId_esc}' \\({chucNang_esc}\\) đang được test bởi {ten_esc} \\({vaiTro_esc}\\)"

    send_reply(update, msg)
def khongLam(update, context):
    userId = (update.message.from_user.id if update.message else None) or update.effective_user.id
    args = context.args

    if not args:
        send_reply(update, "Thiếu id. Ví dụ: /xong 9")
        return

    bugId = args[0]
    if userId not in NGUOI_DUNG:
        send_reply(update, "Bạn chưa được gán vai trò.")
        return

    vaiTro, ten = NGUOI_DUNG[userId]
    dongIdx, dong = bangTinh.timBugTheoId(bugId)

    if not dong:
        send_reply(update, f"Không tìm thấy Id'{bugId}'")
        return

    if vaiTro == "BE":
        bangTinh.capNhatTrangThai(dongIdx, "Status BE", "Không phải làm")
    elif vaiTro == "FE":
        bangTinh.capNhatTrangThai(dongIdx, "Status FE", "Không phải làm")
    elif vaiTro == "Tester":
        bangTinh.capNhatTrangThai(dongIdx, "Status Test", "Không phải làm")

    # Escape MarkdownV2
    bugId_esc = escape_markdown(bugId)
    chucNang_esc = escape_markdown(dong.get("Chức năng", ""))
    vaiTro_esc = escape_markdown(vaiTro)
    ten_esc = escape_markdown(ten)
    tester_mention = mention_user(dong.get("Test",""), NGUOI_DUNG)

    msg = f"ID '{bugId_esc}' \\({chucNang_esc}\\) đã bị cút bởi {ten_esc} \\({vaiTro_esc}\\)"

    send_reply(update, msg)

def hihi(update,context):

    msg = f"sẽ tắt nguồn sau 10s"

    send_reply(update, msg)

def hello(update, context):
    user = update.message.from_user  # Lấy thông tin user
    name = user.username           # Lấy tên (first_name), có thể dùng user.username nếu muốn
    msg = f"Xin chào {name}, chúc bạn một ngày tốt lành!"
    update.message.reply_text(msg)

def dm(update, context):
    user = update.message.from_user  # Lấy thông tin user
    name = user.username           # Lấy tên (first_name), có thể dùng user.username nếu muốn
    msg = f"dmm {name},cmm,mày thích bố láo k?"
    update.message.reply_text(msg)

def escape_markdown(text):
    if not text:
        text = ""
    escape_chars = r'_*[]()~`>#+-=|{}.!'
    return re.sub(f'([{re.escape(escape_chars)}])', r'\\\1', text)


def mention_user(name, nguoi_dung_dict):
    for uid, (vaiTro, ten) in nguoi_dung_dict.items():
        if str(name).strip().lower() == ten.strip().lower():
            return f"[{escape_markdown(ten)}](tg://user?id={uid})"
    return escape_markdown(name)

def trangThai(update, context):
    args = context.args
    if not args:
        send_reply(update, "Thiếu id. Ví dụ: /trangthai 4")
        return

    bugId = args[0]
    _, dong = bangTinh.timBugTheoId(bugId)

    if not dong:
        send_reply(update, f"Không tìm thấy id'{bugId}'")
        return

    msg = (
    f"__ID__: {escape_markdown(bugId)}\n"
    f"ROUTE:     {escape_markdown(dong.get('hmm','')[:50])}\n"
    f"CHỨC NĂNG:     {escape_markdown(dong.get('Chức năng','')[:50])}\n"
    f"MÔ TẢ: {escape_markdown(dong.get('Mô tả bug',''))}\n"
    f"ĐỘ ƯU TIÊN:      {escape_markdown(dong.get('Độ ưu tiên','')[:20])}\n"
    f"Dev FE:      {mention_user(dong.get('Dev FE',''), NGUOI_DUNG)} {escape_markdown('(' + dong.get('Status FE','')[:20] + ')')}\n"
    f"Dev BE:      {mention_user(dong.get('Dev BE',''), NGUOI_DUNG)} {escape_markdown('(' + dong.get('Status BE','')[:20] + ')')}\n"
    f"Tester:      {mention_user(dong.get('Test',''), NGUOI_DUNG)} {escape_markdown('(' + dong.get('Status Test','')[:20] + ')')}\n"
)


    send_reply(update, msg)


def layDanhSach(update, context):
    args = context.args
    if not args:
        send_reply(update, "Tôi thề là tôi chưa gặp {context} bao giờ")
        return

    name = " ".join(args).strip().lower()
    duLieu = bangTinh.layTatCaBug()

    ketQua = []
    for idx, dong in enumerate(duLieu, start=3):
        for role, col, status_col in [("FE", "Dev FE", "Status FE"), 
                                      ("BE", "Dev BE", "Status BE"), 
                                      ("Tester", "Test", "Status Test")]:
            dev = dong.get(col, "").strip().lower()
            status = dong.get(status_col, "").strip().lower()
            if name == dev and status not in ["Không phải làm", "Hoàn thành","không phải làm","hoàn thành","done"]:
                ketQua.append((idx, dong, role, status))

    if not ketQua:
        send_reply(update, f"{escape_markdown(name)} giỏi quá, không có bug nào")
        return

    # Build message
    msg_lines = [f"Đây là danh sách của {escape_markdown(name)}:\n"]
    for row_number, dong, role, status in ketQua:
        msg_lines.append(
            f"ID:{row_number}  {escape_markdown(status)} \n Mô tả: {escape_markdown(dong.get('Mô tả bug',''))[:30]}"
        )
    try:
        send_reply(update, "\n".join(msg_lines))
    except Exception:
        send_reply(update,"Nhiều quá đếm không nổi")
    

# =========================
# PHẦN KIỂM DUYỆT (THÊM MỚI)
# =========================
from telegram.ext import MessageHandler, Filters
import unicodedata

def normalize_vi(s: str) -> str:
    if not s:
        return ""
    s = s.lower()
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")  # bỏ dấu
    s = s.replace("@", "a").replace("$", "s").replace("0", "o").replace("1", "i")
    s = re.sub(r"\s+", " ", s).strip()
    return s

# Danh sách từ cần lọc (không dấu). Bạn tự mở rộng tuỳ nhu cầu.
BAD_WORDS = {
    "dm", "dmm", "dcm", "cmm", "cmmay", "con me", "con me may", "conmemay",
    "dit me", "ditmemay", "djt", "cho", "do ngu", "ngu", "me may","dmmmm","dmmmmmm"
}
HI_WORDS = {
    "xin chao","xin caho","cincaho","xinchao","heelo","hi","heelo","helo"
}
BAD_PATTERNS = [re.compile(rf"(?<!\w){re.escape(w)}(?!\w)") for w in BAD_WORDS]
HI_PATTERNS = [re.compile(rf"(?<!\w){re.escape(w)}(?!\w)") for w in HI_WORDS]

def contains_bad_word(text: str) -> bool:
    norm = normalize_vi(text)
    return any(p.search(norm) for p in BAD_PATTERNS)
def contains_hi_word(text: str) -> bool:
    norm = normalize_vi(text)
    return any(p.search(norm) for p in HI_PATTERNS)

def censor_text(text: str) -> str:
    if not text:
        return ""
    # Che từng token nếu là từ bậy (dựa trên chuẩn hoá)
    tokens = re.findall(r"\w+|\W+", text, flags=re.UNICODE)
    out = []
    for tk in tokens:
        if re.match(r"\w+", tk, flags=re.UNICODE):
            if any(re.search(rf"(?<!\w){re.escape(bw)}(?!\w)", normalize_vi(tk)) for bw in BAD_WORDS):
                # che: giữ ký tự đầu/cuối, giữa là *
                if len(tk) <= 2:
                    masked = "\\*" * len(tk)
                else:
                    masked = f"{escape_markdown(tk[0])}" + "\\*" * (len(tk) - 2) + f"{escape_markdown(tk[-1])}"
                out.append(masked)
            else:
                out.append(escape_markdown(tk))
        else:
            out.append(escape_markdown(tk))
    return "".join(out)

def auto_moderate(update, context):
    msg = update.effective_message
    if not msg or not msg.text:
        return
    text = msg.text
    if contains_bad_word(text):
        user = update.effective_user
        name = user.username or " ".join([x for x in [user.first_name, user.last_name] if x]) or str(user.id)
        name_esc = escape_markdown(name)
        censored = censor_text(text)
        reply = f"Sir {name_esc},Tớ đã xóa tin nhắn của bạn \nHãy giữ lịch sự nhé\nMày có thích bố láo không? "#{censored}"
        send_reply(update, reply)
        # Nếu muốn xoá tin nhắn gốc khi bot là admin, mở comment dưới:
        try:
             context.bot.delete_message(chat_id=msg.chat_id, message_id=msg.message_id)
        except Exception as e:
             print("[INFO] Không thể xoá tin nhắn:", e)
    if contains_hi_word(text):
        user = update.effective_user
        name = user.username or " ".join([x for x in [user.first_name, user.last_name] if x]) or str(user.id)
        name_esc = escape_markdown(name)
        censored = censor_text(text)
        reply = f"Xin chào {name_esc},Chúc bạn một ngày tốt lành "#{censored}"
        send_reply(update, reply)
# =========================
# HẾT PHẦN KIỂM DUYỆT
# =========================


def dangKyLenh(dispatcher):
    # Thêm handler kiểm duyệt: mọi tin nhắn text KHÔNG PHẢI lệnh
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, auto_moderate))

    dispatcher.add_handler(CommandHandler("xong", xong))
    dispatcher.add_handler(CommandHandler("tt", trangThai))
    dispatcher.add_handler(CommandHandler("danglam", dangLam))
    dispatcher.add_handler(CommandHandler("dangtest", dangTest))
    dispatcher.add_handler(CommandHandler("shutdown", hihi))
    dispatcher.add_handler(CommandHandler("bo", khongLam))
    dispatcher.add_handler(CommandHandler("ds", layDanhSach))
    dispatcher.add_handler(CommandHandler(["xinchao","hello","hi","heelo"], hello))
    dispatcher.add_handler(CommandHandler(["dm","conmemay","dmm","ngu","sv","cho","cmm"], dm))

