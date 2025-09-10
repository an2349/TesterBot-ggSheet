import gspread
from oauth2client.service_account import ServiceAccountCredentials
from cauHinh import SHEET_URL

phamVi = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

chungThuc = ServiceAccountCredentials.from_json_keyfile_name("taiKhoan.json", phamVi)
khach = gspread.authorize(chungThuc)
bang = khach.open_by_url(SHEET_URL).get_worksheet(2)

def layTatCaBug():
    all_values = bang.get_all_values()
    header = all_values[1]
    data_rows = all_values[2:]
    result = []

    last_temp_id = ""   # cột B
    last_hmm = ""       # cột A

    for row_idx, row in enumerate(data_rows, start=3):
        if not row:
            continue

        # TEMP_ID = cột B
        temp_id = row[1].strip() if len(row) > 1 and row[1].strip() else last_temp_id
        last_temp_id = temp_id

        # hmm = cột A
        hmm = row[0].strip() if len(row) > 0 and row[0].strip() else last_hmm
        last_hmm = hmm

        dong_dict = {h: v for h, v in zip(header, row)}
        dong_dict["TEMP_ID"] = temp_id
        dong_dict["hmm"] = hmm  # lưu cột A để hiển thị
        result.append(dong_dict)
        #print(f"[DEBUG] Dòng {row_idx} TEMP_ID={temp_id}, hmm={hmm}, Status FE={dong_dict.get('Status FE')}, Status BE={dong_dict.get('Status BE')}")
    return result


def timBugTheoId(bugId):
    """
    bugId có thể là:
    - Số dòng sheet thực tế (int hoặc str) → trực tiếp lấy dòng
    - Tên ô gộp (TEMP_ID) → fallback tìm theo giá trị ô gộp
    """
    duLieu = layTatCaBug()

    # Thử convert bugId thành số dòng
    try:
        dongIdx = int(bugId)
        if 3 <= dongIdx <= len(duLieu) + 2:  # dữ liệu từ dòng 3
            dong = duLieu[dongIdx - 3]
            #print(f"[DEBUG] Dùng số dòng: {dongIdx}, TEMP_ID={dong.get('TEMP_ID')}")
            return dongIdx, dong
    except ValueError:
        pass  # không phải số → fallback tìm TEMP_ID

    # fallback tìm theo TEMP_ID
    bugId_clean = str(bugId).strip().lower()
    for i, dong in enumerate(duLieu, start=3):
        temp_id = str(dong.get("TEMP_ID", "")).strip().lower()
        #print(f"[DEBUG] So sánh TEMP_ID '{temp_id}' với '{bugId_clean}'")
        if temp_id == bugId_clean:
            #print(f"[DEBUG] Tìm thấy bug '{bugId}' tại dòng {i}")
            return i, dong

    print(f"[DEBUG] Không tìm thấy bug '{bugId}'")
    return None, None

def timBugTheoNguoi(name):
    duLieu = layTatCaBug()
    name_clean = str(name).strip().lower()
    ketQua = []

    for i, dong in enumerate(duLieu, start=3):  # dữ liệu từ dòng 3
        # Lấy tên và trạng thái
        devFE = str(dong.get("Dev FE", "")).strip()
        statusFE = str(dong.get("Status FE", "")).strip().lower()
        devBE = str(dong.get("Dev BE", "")).strip()
        statusBE = str(dong.get("Status BE", "")).strip().lower()
        tester = str(dong.get("Test", "")).strip()
        statusTest = str(dong.get("Status Test", "")).strip().lower()

        # Kiểm tra FE
        if devFE.lower() == name_clean and statusFE not in ["xong", "hoàn thành"]:
            ketQua.append((i, dong, "FE"))

        # Kiểm tra BE
        if devBE.lower() == name_clean and statusBE not in ["xong", "hoàn thành"]:
            ketQua.append((i, dong, "BE"))

        # Kiểm tra Tester
        if tester.lower() == name_clean and statusTest not in ["xong", "hoàn thành"]:
            ketQua.append((i, dong, "Test"))

    if not ketQua:
        print(f"[DEBUG] Không tìm thấy bug chưa hoàn thành cho '{name}'")
    return ketQua



def capNhatTrangThai(dongIdx, cotTen, giaTri):
    tieuDe = bang.row_values(2)
    #print(f"[DEBUG] Tên cột: {tieuDe}")
    try:
        cotIdx = tieuDe.index(cotTen) + 1
    except ValueError:
        #print(f"[DEBUG] Lỗi: không tìm thấy cột '{cotTen}'")
        return
    #print(f"[DEBUG] Cập nhật dòng {dongIdx}, cột {cotTen} (index {cotIdx}) → {giaTri}")
    bang.update_cell(dongIdx, cotIdx, giaTri)

