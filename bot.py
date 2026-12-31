# ============================================================
# BOT TELEGRAM - YUL
# File: bot.py
# Chức năng: Menu dịch vụ, xác thực, /buff gọi fl.py,
#            log realtime, /battb và /tattb bật/tắt thông báo
# ============================================================

# ============================================================
# CHỖ ĐIỀN CHỨC NĂNG (SỬA NỘI DUNG Ở ĐÂY)
# ============================================================

FEATURES = [
    {
        "id": 1,
        "name": "Tut mở ghdt",
        "content": """
Link:

https://www.tiktok.com/tpp/webapp/age-verification/dob.html?object_type=82&unified_ab_group=v0&flow_type=1

Hướng Dẫn Mọi Người Xác Minh Độ Tuổi
BƯỚC 1 : SAO CHÉP LINK , VÀO SARI XONG DÁN LÊN , ĐĂNG NHẬP ACC TIKTOK VÀO
BƯỚC 2 : ẤN VÀO DÒNG THỨ 1 XÁC MINH BẰNG KHUÔN MẶT , XONG QUÉT MẶT
BƯỚC 3 : HIỆN ĐÃ XÁC NHẬN TUỔI 
VẬY LÀ XONG
"""
    },
    {
        "id": 2,
        "name": "Tut dame bản quyền tiktok",
        "content": """
Bản quyền vip 

TÚT ĐÁNH GẬY BẢN QUYỀN DMCA TIKTOK — GỠ VIDEO REUP & HẠ KÊNH SAU 30 PHÚT
Link DMCA Form: tiktok.com/legal/report/Copyright · URL Video Gốc · Mẫu Đơn Khiếu Nại Chuẩn

Bước 1 (Xác định URL video vi phạm và chuẩn bị URL gốc làm đối chứng): Sao chép đường link URL của video reup cần gỡ trên TikTok. Chuẩn bị đường link URL của video gốc đã được xuất bản sớm hơn (trên YouTube, Facebook Reels hoặc kênh TikTok của bạn). Mốc thời gian xuất bản của video gốc bắt buộc phải sớm hơn thời điểm đăng của video reup.

Bước 2 (Truy cập Cổng Khiếu Nại Bản Quyền Chính Thức Của TikTok): Mở trình duyệt, truy cập trực tiếp biểu mẫu pháp lý DMCA của TikTok tại: https://www.tiktok.com/legal/report/Copyright

Bước 3 (Điền đầy đủ thông tin pháp lý chủ sở hữu quyền tác giả):
Loại khiếu nại: Chọn 'Bản quyền' (Copyright) -> 'Báo cáo vi phạm bản quyền' (Copyright Infringement Notification).
Mối quan hệ: Chọn 'Tôi là chủ sở hữu bản quyền' (I am the copyright owner).
Tên chủ sở hữu: Điền họ tên thật hoặc tên thương hiệu của bạn.
Email liên hệ: Điền email chính chủ để nhận mã xác thực và thư thông báo kết quả.

Bước 4 (Khai báo chi tiết liên kết vi phạm và bằng chứng đối chứng):
Tại ô 'Liên kết đến tác phẩm bị vi phạm': Dán đường link video gốc (trên YouTube/TikTok/Facebook).
Tại ô 'Liên kết đến tài liệu vi phạm bị cáo buộc': Dán đường link video reup cần gỡ bỏ.
Mô tả tác phẩm: Ghi rõ 'Video do tôi tự sản xuất và chỉnh sửa, tài khoản này đã sao chép trái phép mà không có sự đồng ý'.

Bước 5 (Ký tên điện tử & Gửi đơn khiếu nại): Tích chọn toàn bộ các ô cam đoan pháp lý (chịu trách nhiệm trước pháp luật nếu khai man). Gõ họ tên đầy đủ vào ô Chữ ký điện tử (Electronic Signature) và nhấn nút Gửi (Submit).

Bước 6 (Nhận kết quả gỡ video và phạt gậy kênh sau 30 phút): Hệ thống kiểm duyệt bản quyền tự động của ByteDance sẽ quét đối chiếu mốc thời gian (Timestamp) giữa hai video. Khi xác nhận video gốc được đăng sớm hơn, TikTok sẽ lập tức ẩn video vi phạm sau 30 phút với thông báo: 'Video này không khả dụng do có khiếu nại về bản quyền' và cộng 1 gậy bản quyền (Strike) vào kênh reup. Kênh nhận đủ 3 gậy sẽ bị khóa vĩnh viễn.

Thần chú:
Link DMCA Form: tiktok.com/legal/report/Copyright · URL Video Gốc · Mẫu Đơn Khiếu Nại Chuẩn
"""
    },
    {
        "id": 3,
        "name": "Tut tick xanh",
        "content": """
Tut Lên Tick Xanh
27/12/2026

Tích xanh TikTok (không cần báo)

LƯU Ý : Họ tên, ngày tháng năm sinh trên CCCD phải FAKE y hệt người nổi tiếng

Bước 1:
Lên wikipedia tìm người nổi tiếng, ví dụ anh em tên Nguyễn Văn Thành, thì tìm người tên như vậy, hoặc Nguyễn Thành, Văn Thành đều ok nhé

Bước 2:
Tiktok ae đặt tên giống người nổi tiếng đó, avatar lấy mặt người đó (Username không cần nhé ae)
Ví dụ : Ae tên Nguyễn Văn Vũ, tìm được người nổi tiếng trên wiki tên Lưu Văn Vũ, thì tiktok ae đặt tên mỗi chữ Vũ thôi, xong CCCD ae fake tên Lưu Văn Vũ)

Bước 3:
Tìm 5-7 link báo viết về người đó, càng nhiều càng tốt.

Bước 4:
Ae chụp cccd của chính ae, xong fake họ tên, trùng ngày tháng năm sinh với người đó nhé.

Bước 5:
Phần CCCD điền đúng theo thông tin trên CCCD đã chuẩn bị, đúng Họ tên + Ngày tháng năm sinh
Điền link báo, nhớ điền cả link wikipedia

Bước 6:
Gửi và chờ bú, ae làm từ 6h - 17h giờ việt nam thì sẽ rep trong ngày nhé, làm giờ muộn thì sang ngày sau sẽ rep, thường thì 1-16 tiếng có kết quả.
"""
    },
    {
        "id": 4,
        "name": "Tut mở chat",
        "content": """
• TUT KHÁNG NGHỊ CẮM CHAT TIKTOK

Chuẩn bị:
Chụp ảnh màn hình thông báo lỗi tại phần nhắn tin, nơi xuất hiện nội dung như: "Bạn tạm thời bị chặn..."
Vào cài đặt TikTok, chuyển ngôn ngữ ứng dụng sang Tiếng Anh (English).

Các bước thực hiện:
Bước 1: Vào Hồ sơ -> Menu -> Bộ công cụ cho doanh nghiệp.
Bước 2: Chọn Trung tâm tin nhắn -> Báo cáo sự cố / Kháng nghị.
Bước 3: Tải lên ảnh chụp màn hình thông báo bị hạn chế nhắn tin.
Bước 4: Dán nội dung kháng nghị tiếng Anh bên dưới vào ô mô tả, sau đó bấm Gửi.

Nội dung kháng nghị:
"Hi TikTok Support Team, my account is currently restricted from sending direct messages. I believe this is a technical error because I always follow TikTok's Community Guidelines. This feature is very important for my work and daily communication. Please review and restore my messaging function. Thank you!"

Lưu ý: Sau khi làm xong, treo nick và không nhắn tin bừa bãi trong 1 đến 2 giờ để hệ thống tự động nhả tính năng.
"""
    },
    {
        "id": 5,
        "name": "Tut Dame phiếu",
        "content": """
TUT DAME TIKTOK PHIẾU

BƯỚC 1: AE VÀO HỒ SƠ TIKTOK CHỌN VÀO DẤU 3 GẠCH Ở GÓC HỒ SƠ BÊN PHẢI
BƯỚC 2: AE CHỌN VÀO CÀI ĐẶT VÀ QUYỀN RIÊNG TƯ
BƯỚC 3: AE LƯỚT XUỐNG CHỌN / TRUNG TÂM TRỢ GIÚP /
BƯỚC 4: SAU KHI ẤN VÀO TRUNG TÂM TRỢ GIÚP R AE CHỌN TIẾP / TRÒ CHUYỆN VỚI NHÂN VIÊN /
TIẾP THEO AE SOẠN LÀ / GẶP NHÂN VIÊN
SAU ĐÓ ANH EM ẤN NÚT ĐỎ ( GỬI PHIẾU )
XONG ANH EM GỬI THẦN CHÚ

THẦN CHÚ:
Kính gửi TikTok! Đề nghị khẩn cấp kiểm tra tài khoản @idnannhan về dấu hiệu liên quan đến người dưới 13 tuổi. Vui lòng xác minh độ tuổi, điều tra vi phạm và áp dụng biện pháp xử lý theo chính sách bảo vệ trẻ em. Nếu vi phạm được xác nhận, hãy khóa tài khoản theo quy định.

Up Trang Cá Nhân
"""
    },
    {
        "id": 6,
        "name": "Tut Dame zalo",
        "content": """
Admin: Yul
- Nên dame vào sáng sớm, chiều tối, thứ 7 tỉ lệ sẽ cao hơn!

Bước 1:
- Truy cập link (bật tab ẩn danh):
https://help.zalo.me/lien-he/

Bước 2: (dòng 1)
- Chọn tài khoản doanh nghiệp

Bước 3: (dòng 2)
- Chọn tài khoản thường, zbusiness

Bước 4: (dòng 3)
- Nhập email của bn

Bước 5: (dòng 4)
- Chọn thiết bị bn đang sử dụng

Bước 6: (dòng 5)
- Chọn khác

Bước 7:
NHẬP THẦN CHÚ

Kính gửi: Đội ngũ Hỗ trợ và An toàn cộng đồng Zalo!

Tôi muốn gửi báo cáo về tài khoản Zalo có số điện thoại [SỐ ĐIỆN THOẠI victim] vì tài khoản này có dấu hiệu thường xuyên vi phạm nghiêm trọng các quy định cộng đồng, bao gồm chửi bới, xúc phạm danh dự, nhân phẩm, đe dọa, quấy rối, thao túng tâm lý và phát tán nội dung không phù hợp. Tôi cũng đề nghị Zalo kiểm tra các dấu hiệu vi phạm liên quan đến nội dung bạo lực, giả mạo danh tính, nội dung rác, xâm phạm quyền riêng tư và an toàn người dùng.

Tôi nhận thấy những hành vi trên cần được xem xét nghiêm túc, không chỉ theo chính sách của Zalo mà còn theo các quy định pháp luật Việt Nam, bao gồm Bộ luật Hình sự năm 2015, sửa đổi, bổ sung năm 2017, nếu có đủ căn cứ áp dụng.

Tôi đề nghị Zalo tiến hành xác minh, đánh giá mức độ vi phạm và áp dụng biện pháp xử lý phù hợp. Nếu phát hiện dấu hiệu vi phạm pháp luật, đề nghị phối hợp với cơ quan chức năng có thẩm quyền để giải quyết.

Nếu sự việc không được tiếp nhận và giải quyết thỏa đáng, tôi bảo lưu quyền gửi đơn kiến nghị hoặc khiếu nại đến cơ quan có thẩm quyền theo quy định pháp luật.

Trân trọng!

Bước 8:
- Nhấn tick đồng ý và gửi
Đợi 1-2 ngày
(Lưu ý: nếu chưa có dấu hiệu thì làm lại các bước 3-4 lần, mỗi lần mỗi email khác nhau!)
"""
    },
]

ITEMS_PER_PAGE = 5

# ============================================================
# CODE HỆ THỐNG (KHÔNG CẦN SỬA)
# ============================================================

import asyncio
import os
import re
import signal
import subprocess
import sys
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "9215229299:AAGf3JmKHH00FAl53PYKnSrM1DRHO-dwktQ"
PASSWORD = ["yuldz", "Yuldz"]
authenticated_users = set()

INTRO_TEXT = """📌 GIỚI THIỆU

Admin: Yul

Tiktok: @userxauzai21

Fb: Hoàng Lâm

Phone: 0775531924

Dịch Vụ mxh - Buff mxh - mã nguồn tool Ib

👉 Nhấn /menu để xem thông tin."""

# Trạng thái chờ nhập mục tiêu cho /buff
BUFF_WAIT = set()

# Tiến trình buff: user_id -> {giá_trị: Popen}
BUFF_PROCS: dict[int, dict[str, subprocess.Popen]] = {}

# Tác vụ theo dõi log: (chat_id, value) -> asyncio.Task
LOG_WATCHERS: dict[tuple[int, str], asyncio.Task] = {}

# Trạng thái bật/tắt thông báo log: user_id -> bool (mặc định bật)
NOTIFY_LOG: dict[int, bool] = {}

# Mẫu nhận diện
RE_USERNAME = re.compile(r"^[a-zA-Z0-9._]{2,24}$")
RE_VIDEO_ID = re.compile(r"^\d{10,}$")
RE_VIDEO_URL = re.compile(r"tiktok\.com/@[^/]+/(?:video|photo)/\d+", re.I)
RE_PREFIX = re.compile(r"^(follow|like|view|both)\s*[:|]\s*(.+)$", re.I)

# Lọc mã màu ANSI
ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


def strip_ansi(text: str) -> str:
    return ANSI_RE.sub("", text)


def get_menu_page(page=0):
    total_pages = (len(FEATURES) + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE
    start = page * ITEMS_PER_PAGE
    end = start + ITEMS_PER_PAGE
    page_items = FEATURES[start:end]
    keyboard = []
    for i in range(0, len(page_items), 2):
        row = [
            InlineKeyboardButton(item["name"], callback_data=f"feat_{item['id']}")
            for item in page_items[i:i+2]
        ]
        keyboard.append(row)
    nav_row = []
    if page > 0:
        nav_row.append(InlineKeyboardButton("⬅️ Trang trước", callback_data=f"page_{page-1}"))
    nav_row.append(InlineKeyboardButton(f"📄 {page+1}/{total_pages}", callback_data="noop"))
    if page < total_pages - 1:
        nav_row.append(InlineKeyboardButton("Trang sau ➡️", callback_data=f"page_{page+1}"))
    keyboard.append(nav_row)
    return InlineKeyboardMarkup(keyboard)


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id in authenticated_users:
        await update.message.reply_text(
            "✅ Bạn đã xác thực rồi!\n👉 Nhấn /menu để xem thông tin.",
            parse_mode="HTML"
        )
        return
    await update.message.reply_text(
        "🔒 <b>Yêu cầu mật khẩu</b>\n\nVui lòng nhập mật khẩu để tiếp tục:",
        parse_mode="HTML"
    )


async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text(
            "⛔ Bạn chưa xác thực!\nVui lòng nhấn /start và nhập mật khẩu trước."
        )
        return
    await update.message.reply_text(
        "📖 <b>Danh sách chức năng (Trang 1)</b>\n\nChọn một mục bên dưới 👇",
        parse_mode="HTML",
        reply_markup=get_menu_page(0)
    )


async def handle_password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()
    if user_id in authenticated_users:
        return
    if text in PASSWORD:
        authenticated_users.add(user_id)
        await update.message.reply_text(INTRO_TEXT)
    else:
        await update.message.reply_text(
            "❌ <b>Mật khẩu sai!</b>\nVui lòng nhập lại:",
            parse_mode="HTML"
        )


async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.from_user.id not in authenticated_users:
        await query.edit_message_text("⛔ Bạn chưa xác thực!")
        return
    data = query.data
    if data == "noop":
        return
    if data.startswith("page_"):
        page = int(data.split("_")[1])
        await query.edit_message_text(
            f"📖 <b>Danh sách chức năng (Trang {page+1})</b>\n\nChọn một mục bên dưới 👇",
            parse_mode="HTML",
            reply_markup=get_menu_page(page)
        )
        return
    if data.startswith("feat_"):
        feat_id = int(data.split("_")[1])
        feat = next((f for f in FEATURES if f["id"] == feat_id), None)
        if feat:
            content = feat["content"]() if callable(feat["content"]) else feat["content"]
            back_keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("⬅️ Quay lại menu", callback_data="page_0")]
            ])
            try:
                await query.edit_message_text(
                    content,
                    parse_mode="HTML",
                    reply_markup=back_keyboard
                )
            except Exception:
                await query.message.reply_text(
                    content,
                    reply_markup=back_keyboard
                )
        return


# ============================================================
# PHÂN LOẠI MỤC TIÊU BUFF
# ============================================================

def parse_target(raw: str) -> tuple[str | None, str, str]:
    """Trả (mode, value, lỗi). mode: follow/like/view/both."""
    s = (raw or "").strip()
    if not s:
        return None, "", "rỗng"
    m = RE_PREFIX.match(s)
    if m:
        mode = m.group(1).lower()
        val = m.group(2).strip()
    else:
        mode = ""
        val = s
    if RE_VIDEO_URL.search(val):
        return (mode or "like"), val, ""
    if RE_VIDEO_ID.match(val):
        return (mode or "like"), val, ""
    if RE_USERNAME.match(val):
        return (mode or "follow"), val, ""
    return None, val, "không khớp mẫu username/link video"


def build_cmd(mode: str, value: str) -> list[str]:
    """Tạo lệnh gọi fl.py, dùng Camoufox giải Turnstile."""
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fl.py")
    cmd = [
        sys.executable, script,
        "-u", value,
        "--web", "2",
        "--turnstile", "camoufox",
        "--plain",
        "--turnstile-timeout", "120",
        "-w", "8",
        "-c", "2",
        "--pace", "2.0",
    ]
    if mode == "follow":
        cmd += ["-m", "follow"]
    elif mode == "like":
        cmd += ["-m", "like"]
    elif mode == "view":
        cmd += ["-m", "view"]
    elif mode == "both":
        cmd += ["-m", "like+view"]
    return cmd


def log_path_for(value: str) -> str:
    safe = re.sub(r"[^a-zA-Z0-9._-]", "_", value)[:40]
    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        f"buff_{safe}.log"
    )


def start_buff(user_id: int, mode: str, value: str) -> tuple[bool, str, str]:
    """Khởi chạy fl.py cho một mục tiêu. Trả (thành công, thông điệp, log_path)."""
    log_path = log_path_for(value)
    try:
        if os.path.exists(log_path):
            open(log_path, "w").close()
    except Exception:
        pass
    cmd = build_cmd(mode, value)
    try:
        log_f = open(log_path, "ab")
        proc = subprocess.Popen(
            cmd,
            stdout=log_f,
            stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL,
            start_new_session=True,
        )
    except Exception as e:
        return False, f"lỗi khởi chạy: {e}", log_path
    BUFF_PROCS.setdefault(user_id, {})[value] = proc
    return True, f"PID {proc.pid} → log {os.path.basename(log_path)}", log_path


# ============================================================
# ĐỌC LOG VÀ THEO DÕI REALTIME
# ============================================================

def read_log_tail(path: str, lines: int = 15) -> str:
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            data = f.readlines()
        tail = strip_ansi("".join(data[-lines:])).strip()
        if len(tail) > 3500:
            tail = tail[-3500:]
        return tail
    except Exception:
        return ""


def escape_html(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


async def watch_log(context: ContextTypes.DEFAULT_TYPE, chat_id: int, user_id: int,
                     value: str, proc: subprocess.Popen, path: str):
    """Đọc log mới và gửi về Telegram khi tiến trình còn chạy, chống spam."""
    last_size = os.path.getsize(path) if os.path.exists(path) else 0
    last_content = ""
    while True:
        await asyncio.sleep(5)
        alive = proc.poll() is None
        chunk = ""
        if os.path.exists(path):
            try:
                size = os.path.getsize(path)
                if size < last_size:
                    last_size = 0
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    f.seek(last_size)
                    chunk = f.read()
                    last_size = f.tell()
            except Exception:
                chunk = ""
        if chunk and NOTIFY_LOG.get(user_id, True):
            lines = [strip_ansi(ln) for ln in chunk.splitlines() if ln.strip()]
            filtered = [ln for ln in lines if ln != last_content]
            if filtered:
                msg = "\n".join(filtered[-5:])
                if len(msg) > 3000:
                    msg = msg[-3000:]
                last_content = filtered[-1]
                try:
                    await context.bot.send_message(
                        chat_id=chat_id,
                        text=f"📜 <b>{escape_html(value)}</b>:\n<pre>{escape_html(msg)}</pre>",
                        parse_mode="HTML"
                    )
                except Exception:
                    pass
        if not alive:
            if NOTIFY_LOG.get(user_id, True):
                try:
                    await context.bot.send_message(
                        chat_id=chat_id,
                        text=f"✅ Tiến trình <b>{escape_html(value)}</b> đã kết thúc (mã {proc.returncode}).",
                        parse_mode="HTML"
                    )
                except Exception:
                    pass
            break


def start_log_watcher(context: ContextTypes.DEFAULT_TYPE, chat_id: int, user_id: int,
                      value: str, proc: subprocess.Popen, path: str):
    key = (chat_id, value)
    old = LOG_WATCHERS.get(key)
    if old and not old.done():
        old.cancel()
    task = asyncio.create_task(watch_log(context, chat_id, user_id, value, proc, path))
    LOG_WATCHERS[key] = task


# ============================================================
# LỆNH /buff, /status, /logs, /stopbuff, /battb, /tattb
# ============================================================

async def buff_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    BUFF_WAIT.add(user_id)
    await update.message.reply_text(
        "🎯 Nhập mục tiêu cần buff:\n\n"
        "- Username TikTok (không có @) → Follow\n"
        "- Link video TikTok hoặc Video ID → Like (tim)\n"
        "- Tiền tố tùy chọn: like:, view:, both:\n"
        "- Nhiều mục tiêu cách nhau bằng dấu phẩy"
    )


async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    procs = BUFF_PROCS.get(user_id, {})
    if not procs:
        await update.message.reply_text("📭 Không có tiến trình buff nào.")
        return
    lines = ["📊 <b>Tiến trình buff:</b>"]
    for value, proc in procs.items():
        rc = proc.poll()
        state = "🟢 đang chạy" if rc is None else f"🔴 đã dừng (mã {rc})"
        lines.append(f"- <b>{escape_html(value)}</b>: {state}")
        tail = read_log_tail(log_path_for(value), 10)
        if tail:
            lines.append(f"<pre>{escape_html(tail)}</pre>")
    text = "\n".join(lines)
    if len(text) > 4000:
        text = text[:4000] + "\n..."
    await update.message.reply_text(text, parse_mode="HTML")


async def logs_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    args = context.args
    if not args:
        procs = BUFF_PROCS.get(user_id, {})
        if not procs:
            await update.message.reply_text("📭 Không có mục tiêu nào. Dùng /logs <mục_tiêu>.")
            return
        value = next(iter(procs))
    else:
        value = args[0].strip()
    tail = read_log_tail(log_path_for(value), 20)
    if not tail:
        await update.message.reply_text(f"📭 Không có log cho {value}.")
        return
    msg = f"📜 Log <b>{escape_html(value)}</b>:\n<pre>{escape_html(tail)}</pre>"
    if len(msg) > 4000:
        msg = msg[:4000] + "\n..."
    await update.message.reply_text(msg, parse_mode="HTML")


async def stopbuff_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    procs = BUFF_PROCS.get(user_id, {})
    if not procs:
        await update.message.reply_text("📭 Không có tiến trình buff nào để dừng.")
        return
    stopped = []
    for value, proc in procs.items():
        if proc.poll() is None:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            except Exception:
                proc.terminate()
            stopped.append(value)
    BUFF_PROCS[user_id] = {}
    await update.message.reply_text(
        f"🛑 Đã dừng {len(stopped)} tiến trình:\n" + "\n".join(f"- {v}" for v in stopped)
    )


async def battb_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Bật thông báo log."""
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    NOTIFY_LOG[user_id] = True
    await update.message.reply_text("🔔 Đã bật thông báo log.")


async def tattb_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Tắt thông báo log."""
    user_id = update.effective_user.id
    if user_id not in authenticated_users:
        await update.message.reply_text("⛔ Bạn chưa xác thực!")
        return
    NOTIFY_LOG[user_id] = False
    await update.message.reply_text("🔕 Đã tắt thông báo log.")


# ============================================================
# XỬ LÝ TIN NHẮN VĂN BẢN
# ============================================================

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    text = update.message.text.strip()
    if user_id not in authenticated_users:
        if text in PASSWORD:
            authenticated_users.add(user_id)
            await update.message.reply_text(INTRO_TEXT)
        else:
            await update.message.reply_text(
                "❌ <b>Mật khẩu sai!</b>\nVui lòng nhập lại:",
                parse_mode="HTML"
            )
        return
    if user_id in BUFF_WAIT:
        BUFF_WAIT.discard(user_id)
        items = [x.strip() for x in text.split(",") if x.strip()]
        if not items:
            await update.message.reply_text("⚠️ Danh sách rỗng. Gửi /buff để thử lại.")
            return
        results = []
        for raw in items:
            mode, value, err = parse_target(raw)
            if err:
                results.append(f"⚠️ {escape_html(raw)}: từ chối — {escape_html(err)}")
                continue
            ok, msg, log_path = start_buff(user_id, mode, value)
            if ok:
                results.append(f"✅ {escape_html(value)} [{mode.upper()}] → {escape_html(msg)}")
                proc = BUFF_PROCS[user_id][value]
                start_log_watcher(context, chat_id, user_id, value, proc, log_path)
            else:
                results.append(f"❌ {escape_html(value)}: {escape_html(msg)}")
        await update.message.reply_text("\n".join(results), parse_mode="HTML")
        return

def main():
    import time
    print("🤖 Yul bot đang khởi động...")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("menu", menu_cmd))
    app.add_handler(CommandHandler("help", menu_cmd))
    app.add_handler(CommandHandler("buff", buff_cmd))
    app.add_handler(CommandHandler("status", status_cmd))
    app.add_handler(CommandHandler("logs", logs_cmd))
    app.add_handler(CommandHandler("stopbuff", stopbuff_cmd))
    app.add_handler(CommandHandler("battb", battb_cmd))
    app.add_handler(CommandHandler("tattb", tattb_cmd))
    app.add_handler(CallbackQueryHandler(handle_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("✅ Bot Yul sẵn sàng!")
    while True:
        try:
            app.run_polling()
            break
        except Exception as e:
            if "Conflict" in str(e):
                print("⚠️ Xung đột polling, thử lại sau 5 giây...")
                time.sleep(5)
                continue
            raise

if __name__ == "__main__":
    main()
