import json
import os
import re
import threading
from apscheduler.schedulers.background import BackgroundScheduler
import pytz
import time
from cauHinh import CHAT_ID, NGUOI_DUNG
import bangTinh

CHECKPOINT_FILE = "checkpoint.json"

def load_checkpoint():
    if not os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
            json.dump({"lastRow":0, "lastTempId":[]}, f, ensure_ascii=False)
        return {"lastRow":0, "lastTempId":[]}
    try:
        with open(CHECKPOINT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
            json.dump({"lastRow":0, "lastTempId":[]}, f, ensure_ascii=False)
        return {"lastRow":0, "lastTempId":[]}

def save_checkpoint(data):
    with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def escape_markdown(text):
    if not text:
        return ""
    escape_chars = r'_*[]()~`>#+-=|{}.!'
    return re.sub(f'([{re.escape(escape_chars)}])', r'\\\1', text)

def mention_user(name, nguoi_dung_dict):
    for uid, (role, ten) in nguoi_dung_dict.items():
        if str(name).strip().lower() == ten.strip().lower():
            return f"[{escape_markdown(ten)}](tg://user?id={uid})"
    return escape_markdown(name)

def send_message(bot, text):
    bot.send_message(chat_id=CHAT_ID, text=text, parse_mode="MarkdownV2")

def nhac(bot):
    duLieu = bangTinh.layTatCaBug()
    print(f"[DEBUG] Nhắc nhở: tổng số bug: {len(duLieu)}")

    # Lưu bug theo người và vai trò
    user_bug_dict = {}

    for idx, dong in enumerate(duLieu):
        row_number = idx + 3
        temp_id = dong.get("Mô tả bug", "").strip()[:20]

        """"# FE
        devFE = dong.get("Dev FE", "").strip()
        statusFE = dong.get("Status FE", "").strip().lower()
        if devFE and statusFE not in ["hoàn thành","chờ api","đang làm","đang test","không phải làm"]:
            key = (devFE.lower(), "FE")
            user_bug_dict.setdefault(key, []).append(f"ID{row_number} mô tả {temp_id}")
         """
        # BE
        devBE = dong.get("Dev BE", "").strip()
        statusBE = dong.get("Status BE", "").strip().lower()
        if devBE and devBE in ["an","An"] and statusBE not in ["hoàn thành","chờ api","đang làm","đang test","không phải làm"]:
            key = (devBE.lower(), "BE")
            user_bug_dict.setdefault(key, []).append(f"{row_number} mô tả {temp_id}")
  
       

    for (user, role_name), bugs in user_bug_dict.items():
           user_tag = mention_user(user, NGUOI_DUNG)
           for i in range(0, len(bugs), 10):
               batch = bugs[i:i+10]
               text = f"{user_tag} sửa xong chưa:\n" + "\n".join(batch)
               try:
                   send_message(bot, escape_markdown(text))
                   time.sleep(3)  # tránh spam quá nhanh
               except Exception as e:
                   if "Flood control exceeded" in str(e):
                       wait_time = int(re.search(r"\d+", str(e)).group())
                       time.sleep(wait_time + 1)





def kiem_tra_bug_moi(bot):
    checkpoint = load_checkpoint()
    duLieu = bangTinh.layTatCaBug()
    soDong = len(duLieu)
    
    if soDong and soDong != checkpoint["lastRow"]:
        for idx, dong in enumerate(duLieu):
            temp_id = dong.get("Mô tả bug", "").strip()
            if temp_id not in checkpoint["lastTempId"]:
                temp = temp_id[:30]
                row_number = idx + 3  # số dòng
                devBE = dong.get("Dev BE", "").strip()
                send_message(bot, f"Bug mới \nDòng {row_number}\nMô tả {temp} \n {devBE}") 
                checkpoint["lastTempId"].append(temp_id)
        checkpoint["lastRow"] = soDong
        save_checkpoint(checkpoint)


            #print(f"[DEBUG] Bug mới: {temp_id}")
            
def createSave():
       checkpoint = load_checkpoint()
       duLieu = bangTinh.layTatCaBug()
       soDong = len(duLieu) + 2
       for idx, dong in enumerate(duLieu):
            temp_id = dong.get("Mô tả bug", "").strip()
            checkpoint["lastTempId"].append(temp_id)
       checkpoint["lastRow"] = soDong
       save_checkpoint(checkpoint)
       
def batLich(bot):
    createSave()
    def run():
        lich = BackgroundScheduler(timezone=pytz.timezone("Asia/Ho_Chi_Minh"))
        lich.add_job(lambda: nhac(bot), "interval", minutes=60)
        lich.add_job(lambda: kiem_tra_bug_moi(bot), "interval", seconds=60)
        lich.start()
        print("[DEBUG] Scheduler started")
      
        while True:
            time.sleep(1)
    threading.Thread(target=run, daemon=True).start()

