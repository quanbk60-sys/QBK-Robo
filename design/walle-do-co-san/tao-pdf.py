# Tạo PDF hướng dẫn hàn Wall-E: 2 tấm PCB 18×24, firmware DB-Wall-E Custom GPIO, hàn dây không Dupont
# Chạy: python3 tao-pdf.py huong-dan-lap-walle.pdf   (ảnh lấy trong thư mục anh/, chụp từ so-do-mach.html)
import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, ListFlowable, ListItem, KeepTogether)
from PIL import Image as PILImage

OUT = sys.argv[1] if len(sys.argv) > 1 else 'huong-dan-lap-walle.pdf'
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh')
pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
INK = colors.HexColor('#1f2430'); BODY = colors.HexColor('#2a2f36'); MUTED = colors.HexColor('#5d6670')
ACC = colors.HexColor('#b8621f'); LINE = colors.HexColor('#d6dbe3'); HEAD = colors.HexColor('#f3f1ec'); ALT = colors.HexColor('#f8f9fc')
WARN = colors.HexColor('#b4541f')
W = 515

TITLE = ParagraphStyle('t', fontName='DVB', fontSize=25, leading=31, textColor=INK)
SUB = ParagraphStyle('s', fontName='DVB', fontSize=12.5, leading=17, textColor=ACC, spaceAfter=8)
H1 = ParagraphStyle('h1', fontName='DVB', fontSize=17, leading=22, textColor=INK, spaceBefore=2, spaceAfter=6)
H2 = ParagraphStyle('h2', fontName='DVB', fontSize=12, leading=16, textColor=ACC, spaceBefore=8, spaceAfter=4)
P = ParagraphStyle('p', fontName='DV', fontSize=9.3, leading=13.3, textColor=BODY, spaceAfter=4)
SM = ParagraphStyle('sm', parent=P, fontSize=8, leading=11, textColor=MUTED)
CELL = ParagraphStyle('c', fontName='DV', fontSize=8.4, leading=11.2, textColor=BODY)
CELLB = ParagraphStyle('cb', parent=CELL, fontName='DVB')
TH = ParagraphStyle('th', parent=CELL, fontName='DVB', fontSize=8, textColor=INK)
NOTE = ParagraphStyle('n', parent=P, fontSize=8.8, leading=12.4)


def tbl(head, rows, widths, bold_first=False):
    data = [[Paragraph(h, TH) for h in head]] if head else []
    for r in rows:
        data.append([Paragraph(str(c), CELLB if (bold_first and i == 0) else CELL) for i, c in enumerate(r)])
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [('GRID', (0, 0), (-1, -1), 0.5, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
          ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
          ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4)]
    if head: st.append(('BACKGROUND', (0, 0), (-1, 0), HEAD))
    for i in range(2 if head else 1, len(data), 2): st.append(('BACKGROUND', (0, i), (-1, i), ALT))
    t.setStyle(TableStyle(st)); return t


def note(title, text, color=ACC):
    t = Table([[Paragraph(f'<font name="DVB" color="{color.hexval()}">{title}.</font> {text}', NOTE)]], colWidths=[W])
    t.setStyle(TableStyle([('LINEBEFORE', (0, 0), (0, 0), 2.5, color), ('BACKGROUND', (0, 0), (-1, -1), ALT),
                           ('LEFTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return t


def bullets(items):
    return ListFlowable([ListItem(Paragraph(x, P), leftIndent=12, value='•') for x in items],
                        bulletType='bullet', start='•', leftIndent=12, bulletFontName='DV', bulletFontSize=9)


def img(name, width=W, maxh=None):
    path = os.path.join(IMG, name); w, h = PILImage.open(path).size
    ih = width * h / w
    if maxh and ih > maxh: width, ih = maxh * w / h, maxh
    im = Image(path, width=width, height=ih); im.hAlign = 'CENTER'; return im


def footer(c, d):
    c.saveState(); c.setFont('DV', 7.5); c.setFillColor(MUTED)
    c.drawString(40, 22, 'QBK-Robo Wall-E · 2 tấm PCB 18×24 · firmware DB-Wall-E Custom GPIO · hàn dây')
    c.drawRightString(555, 22, f'Trang {d.page}'); c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40,
                      title='QBK-Robo Wall-E · hướng dẫn hàn', author='QBK-Robo')
doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(40, 40, W, 762, id='f')], onPage=footer)])
S = []

# ---------- 1. Tổng quan + đồ ----------
S += [Paragraph('QBK-Robo Wall-E', TITLE), Paragraph('Hướng dẫn hàn · 2 tấm PCB 18 × 24 lỗ · không dùng dây Dupont', SUB),
      Paragraph('Phần mềm: firmware miễn phí <b>"DB-WALL-E Robot Big Custom GPIO"</b> của DB-Robot (dbrobot.vn, tác giả @hoanganhsell), đã nạp. '
                'Chân nối theo đúng <b>bản đồ chân mặc định</b> của firmware, chỉ đổi 5 ô trên trang cấu hình (mục 7). '
                'Vỏ: Droid-E3D Cyberbrick Edition, phần nhựa lắp theo sách gốc.', P),
      Paragraph('1 · Đồ dùng', H1),
      tbl(['Món', 'SL', 'Ghi chú'], [
          ['ESP32-S3 N16R8 + 2 thanh header đực 20 chân', '1', 'Tháo camera. Hàn header rồi hàn lên tấm 1'],
          ['Tấm PCB 18 × 24 lỗ (cột 1–18, hàng A–X)', '2', 'Tấm 1: board + servo · Tấm 2: ampli + đo pin + nguồn'],
          ['Màn 1.8" ST7735 128×160 (8 chân)', '1', 'Dùng hàng chân cong đi kèm'],
          ['Mic INMP441 · TOF050C (VL6180X) · nút chạm TTP223', '1 mỗi loại', 'Hàn header vàng đi kèm'],
          ['Ampli MAX98357A + cọc vít xanh · loa', '1', 'Cắt đầu cắm trắng của loa'],
          ['Mạch sạc V713 · công tắc trượt', '1', 'Cổng USB-A đi kèm không dùng'],
          ['Đế 2 pin 18650 + 2 pin Beston 3300 mAh', '1 + 2', '<b>Phải nối song song</b> (đo ra 3,7–4,2 V)'],
          ['Trở 100k', '2', 'Cầu chia đo pin (anh có 10)'],
          ['Tụ 470 µF 16V', '2', 'Không bắt buộc'],
          ['Dây đỏ/đen đã tuốt đầu', '~20 đôi', 'Đỏ: 5V, 3V3 · Đen: GND · Tín hiệu: màu nào cũng được, dán băng keo ghi số chân'],
          ['3 đèn Edison', '2 (+1)', '2 bóng nối tiếp giữa 5V và GND'],
          ['Servo 360° · servo 180°', '2 · 3', 'Đang về'],
      ], [205, 55, 255]),
      Spacer(1, 6),
      note('Không dùng', 'camera OV3660, mạch MX1508 (đỏ), 2 motor N20, SHT31, cổng USB-A.'),
      PageBreak()]

# ---------- 2. Sơ đồ nối dây ----------
S += [Paragraph('2 · Sơ đồ nối dây', H1),
      Paragraph('Mỗi chân module nối tới chân nào của board. Đường đứt là dây servo cổ đi sang hàng chân bên kia. '
                'Chân 35, 36, 37 là của PSRAM, không hàn gì. Chân 0, 19, 20, 46, 45, 47, 48, 38, 39, 40 để trống.', P),
      img('so-do-noi-day.jpg', maxh=640), PageBreak()]

# ---------- 3. Hai tấm PCB ----------
S += [Paragraph('3 · Tấm 1: board ESP32 + 5 servo', H1),
      Paragraph('Nhìn từ mặt trên. Gọi lỗ theo cột-hàng, ví dụ <b>5E</b> = cột 5 hàng E. <b>Cầu thiếc và dây đều hàn ở mặt dưới</b>. '
                'Vạch bạc = cầu thiếc nối lỗ liền nhau cùng hàng. Đường đứt = dây có vỏ. Vạch đỏ/đen/cam dọc = thanh nguồn (dây tuốt vỏ hàn dọc cột).', P),
      note('Đã đối chiếu ảnh thật', '2 hàng chân cách <b>10 lỗ</b>: hàng TX…GND ở <b>cột 5</b>, hàng 3V3…5V ở <b>cột 15</b>, từ hàng <b>E</b> (ăng-ten) tới <b>X</b> (USB). '
           'Hình vẽ đúng chiều như cầm tấm: <b>hàng A ở dưới, X ở trên, cột 1 bên trái</b>.'),
      Spacer(1, 4), img('tam-1.jpg', maxh=470), PageBreak(),
      Paragraph('Tấm 1 · danh sách mối hàn', H2),
      tbl(['Mối hàn (mặt dưới)', 'Làm gì'], [
          ['Hàng chân board', 'Hàn 2 thanh header vào board (nhựa đen ở mặt dưới board). Ăng-ten về hàng A, USB về hàng X. Hàng TX…GND ở cột 5, hàng 3V3…5V ở cột 15, từ hàng E tới X. Hàn 40 chân.'],
          ['Cột 1 · cột 2 (A→X)', 'Dây đen tuốt vỏ dọc cột 1 = thanh GND, dây đỏ dọc cột 2 = thanh 5V (cho servo).'],
          ['Cột 15 (A→E)', 'Dây tuốt vỏ từ 15E (chân 3V3) xuống 15A = thanh 3V3. Lỗ 15A–15D cho 3V3 của màn, mic, TOF, nút chạm.'],
          ['Cột 18 (A→X)', 'Dây đen dọc cột 18 = GND cho màn, mic, TOF, nút chạm.'],
          ['Dây 1A → 18A', 'Nối GND cột 1 với GND cột 18 (dây có vỏ, dọc mép A).'],
          ['Dây 15X → 2X · dây 5X → 1X', 'Chân 5V board vào thanh 5V, chân GND board vào thanh GND.'],
          ['Header 3 chân ở cột 1–2–3, hàng G H I J K', 'Cột 1 = GND (dây nâu servo), cột 2 = 5V (đỏ), cột 3 = tín hiệu (cam).'],
          ['Cầu G, H, I, J: 3→5', 'GPIO 1, 2, 42, 41 sang tín hiệu servo bánh trái, bánh phải, tay trái, tay phải. <b>Hàng K không cầu</b> (5K là GPIO40).'],
          ['Dây 16U → 3K', 'GPIO12 sang servo cổ (dây có vỏ, đi dưới board).'],
          ['Cầu 15–16 hàng G H I J K L M N O P R S T U V W', 'Lỗ cột 16 kế bên mỗi chân để hàn dây đi xa. Hàng Q (46) không cầu. Cột 17 để trống.'],
          ['Cầu 4U–5U', 'GPIO21: dây nút chạm hàn vào 4U.'],
          ['Tụ 1B–2B', 'Chân dài (+) vào 2B. Không có tụ thì bỏ qua.'],
          ['2C · 1C', 'Dây 5V và GND từ tấm 2 (17A, 18A) vào đây.'],
      ], [170, 345], bold_first=True),
      Paragraph('Dây đi xa (tấm 1)', H2),
      tbl(['Lỗ', 'GPIO', 'Dây tới'], [
          ['16G · 16H · 16I', '4 · 5 · 6', 'Mic WS · SCK · SD'], ['16J · 16K · 16L', '7 · 15 · 16', 'Tấm 2: 2G (DIN) · 2H (BCLK) · 2I (LRC)'],
          ['16M · 16P', '17 · 3', 'TOF050C SDA · SCL'], ['16R · 16S · 16O', '9 · 10 · 8', 'Màn SCL · SDA · DC'],
          ['16N · 16W · 16V', '18 · 14 · 13', 'Màn RST · CS · BLK'], ['16T', '11', 'Tấm 2: 8R (đo pin)'],
          ['4U', '21', 'Nút chạm I/O'], ['15A–15D · cột 18', '3V3 · GND', 'VDD/VCC/VIN và GND của màn, mic, TOF, nút chạm'],
      ], [110, 80, 325], bold_first=True),
      PageBreak(),
      Paragraph('4 · Tấm 2: ampli + đo pin + nguồn', H1),
      img('tam-2.jpg', maxh=470), Spacer(1, 4),
      tbl(['Mối hàn (mặt dưới)', 'Làm gì'], [
          ['Ampli: 7 chân ở cột 3, hàng C→I', 'Header quay về cột 3, thân ampli về cột 4–10: 3C Vin · 3D GND · 3E SD · 3F GAIN · 3G DIN · 3H BCLK · 3I LRC.'],
          ['Cầu 2–3 hàng G, H, I', 'Dây từ tấm 1: 16J → 2G (DIN), 16K → 2H (BCLK), 16L → 2I (LRC).'],
          ['Dây 3D → 18D · dây 3C → 17C', 'GND ampli vào thanh GND, Vin vào thanh 5V. GAIN, SD để trống.'],
          ['Cột 17 · 18 (A→X)', 'Thanh 5V, GND. Dây 17A → tấm 1 2C, dây 18A → tấm 1 1C.'],
          ['Trở 1: 6N–6R · trở 2: 7R–7V', 'Cầu 5N–6N, 6R–8R, 7V–8V. Dây từ chấm B+ V713 vào 5N. Dây 8R → tấm 1 16T. Dây 8V → 18V.'],
          ['Tụ 17K–18K', 'Chân dài (+) vào 17K.'],
          ['17X · 18X', '5V sau công tắc vào 17X, 5V− của V713 vào 18X.'],
          ['17U · 18U', 'Đèn Edison: + bóng 1 vào 17U, − bóng 2 vào 18U, giữa 2 bóng nối nhau.'],
          ['Cọc vít trên ampli', 'Loa: cắt đầu cắm trắng, đỏ vào +, đen vào −.'],
      ], [170, 345], bold_first=True),
      PageBreak()]

# ---------- 5. Nguồn ----------
S += [Paragraph('5 · Nguồn', H1), img('so-do-nguon.jpg'), Spacer(1, 6),
      note('Đế pin phải song song', 'lắp 2 pin, đo 2 dây đỏ–đen của đế. <b>3,7–4,2 V</b>: song song, dùng được. '
           '<b>7,4–8,4 V</b>: nối tiếp, <b>không được hàn vào V713</b> (dùng 1 pin hoặc đổi dây đế sang song song).', WARN), Spacer(1, 4),
      note('Đo V713 trước khi hàn pin', 'cắm sạc USB-C, đo 2 chấm "5V + −" cạnh trái phải ra khoảng 5V. Đúng thì 2 chấm "+ −" mép trên là chỗ hàn pin.', WARN), Spacer(1, 4),
      note('5 servo ăn chung nguồn', 'robot tự khởi động lại khi servo chạy là sụt nguồn: sạc đầy pin, thêm tụ; vẫn bị thì mua mạch tăng áp 5V 3A riêng cho servo.'),
      Spacer(1, 10),
      Paragraph('6 · Bảng chân', H1),
      tbl(['Module', 'Chân module', 'GPIO'], [
          ['Màn 1.8" ST7735', 'SCL · SDA · DC · RST · CS · BLK', '9 · 10 · 8 · 18 · 14 · 13'],
          ['Mic INMP441', 'WS · SCK · SD · L/R', '4 · 5 · 6 · GND'],
          ['Ampli MAX98357A', 'DIN · BCLK · LRC', '7 · 15 · 16'],
          ['TOF050C', 'SDA · SCL', '17 · 3'],
          ['Nút chạm TTP223', 'I/O', '<b>21</b> (đổi trên trang)'],
          ['Đo pin', 'điểm giữa 2 trở 100k', '<b>11</b> (đổi trên trang)'],
          ['Servo', 'bánh trái · bánh phải · tay trái · tay phải · cổ', '1 · 2 · 42 · 41 · 12'],
      ], [130, 215, 170], bold_first=True),
      PageBreak()]

# ---------- 7. Trang cấu hình ----------
S += [Paragraph('7 · Trang cấu hình firmware', H1),
      Paragraph('Robot đã vào wifi nhà: điện thoại nối cùng wifi, mở <b>IP-của-robot:8080</b> (xem IP trong app modem, tên thiết bị kiểu Xiaozhi/espressif). '
                'Chưa có wifi nhà thì vào wifi robot phát ra, mở <b>192.168.4.1:8080</b>.', P),
      tbl(['Mục trên trang', 'Mặc định', 'Đổi thành'], [
          ['Siêu âm TRIG · ECHO', 'GPIO 11 · 46', '<b>– không lắp –</b> cả hai'],
          ['WS2812 DIN', 'GPIO 47', '<b>– không lắp –</b>'],
          ['Chân chạm', '– không lắp –', '<b>GPIO 21</b>, mức CAO'],
          ['Chân đo áp', '– không lắp –', '<b>GPIO 11</b>'],
          ['Chip màn', 'Tự động (ST7789 240×320)', '<b>ST7735 128×160</b>'],
          ['Bánh, tay, cổ, VL53L0X, màn, mic, loa', 'mặc định', 'giữ nguyên'],
      ], [170, 150, 195], bold_first=True),
      Spacer(1, 6),
      note('Thứ tự bấm', 'đổi siêu âm, WS2812 về "không lắp", chân chạm 21 → <b>Chỉ lưu</b> → ô "Chân đo áp" hiện GPIO 11, chọn 11 → chọn chip màn → <b>LƯU &amp; KHỞI ĐỘNG LẠI</b>.'),
      Spacer(1, 4),
      note('Cảm biến khoảng cách', 'trang ghi VL53L0X, TOF050C là VL6180X. Có thể vẫn đo được. Không được thì robot vẫn chạy, chỉ mất tự tránh vật cản.', WARN),
      PageBreak()]

# ---------- 8. 28 bước hàn (hình 3D, nội dung lấy từ han-pcb-3d.html) ----------
import re
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'han-pcb-3d.html'), encoding='utf-8').read()
STEPS = re.findall(r"\{g:'([^']*)',t:'([^']*)'.*?h:`(.*?)`\}", _src, re.S)
def conv(h):
    out = []; warn = re.findall(r'<div class="warn">(.*?)</div>', h, re.S); h = re.sub(r'<div class="warn">.*?</div>', '', h, flags=re.S)
    intro = h.split('<ul>')[0].strip()
    if intro: out.append(Paragraph(intro, P))
    items = re.findall(r'<li>(.*?)</li>', h, re.S)
    if items: out.append(bullets(items))
    for w in warn: out += [Spacer(1, 3), note('Lưu ý', w, WARN)]
    return out
def pair(i):
    cells = [[img(f'h{i}A.jpg', width=253), img(f'h{i}B.jpg', width=253)]]
    t = Table(cells, colWidths=[257, 257]); t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 2), ('RIGHTPADDING', (0, 0), (-1, -1), 2), ('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    return t
S += [Paragraph('8 · 28 bước hàn (hình 3D)', H1),
      Paragraph('Mỗi bước 2 hình chụp từ mô hình 3D <b>han-pcb-3d.html</b> (mở bằng trình duyệt để xoay, phóng to). '
                'Đồ của bước đang làm tô cam nhẹ và có nhãn: nhãn đen = chân module, nhãn cam = lỗ trên tấm. '
                'Hình "mặt dưới" là tấm đã lật ngang như khi cầm hàn: <b>cột 1 nằm bên phải</b>. Hàn tới đâu kiểm tra tới đó; mỗi lần hàn thêm thì rút USB, tắt công tắc.', P)]
group = None
for i, (g, t, h) in enumerate(STEPS):
    if i == 0: continue
    blk = []
    if g != group: group = g; blk.append(Paragraph(g, SUB))
    blk += [Paragraph(t, H2), pair(i), Spacer(1, 3)] + conv(h) + [Spacer(1, 8)]
    S.append(KeepTogether(blk))
S.append(PageBreak())

# ---------- 9. Sự cố ----------
S += [Paragraph('9 · Xử lý sự cố', H1),
      tbl(['Hiện tượng', 'Nguyên nhân hay gặp', 'Cách xử lý'], [
          ['Nạp báo "Chip not detected"', 'Chip chưa vào chế độ nạp', 'Giữ BOOT, bấm thả RST, thả BOOT rồi nạp lại; hoặc cắm cổng USB-C còn lại'],
          ['Không thấy wifi robot', 'Robot đã vào wifi nhà', 'Mở IP:8080 qua wifi nhà; muốn phát lại: bấm RST rồi bấm nhanh BOOT, hoặc tắt modem'],
          ['Màn trắng hoặc đen', 'Sai chip màn, sai dây', 'Chọn ST7735 128×160, kiểm 6 dây 9/10/8/18/14/13'],
          ['Màn sai màu, lệch mép', 'Kiểu màn khác chuẩn', 'Đổi đảo màu, RGB/BGR, xoay trong trang cấu hình'],
          ['Không nghe, không nói được', 'Đảo dây I2S, L/R mic hở', 'Kiểm 4/5/6, 7/15/16, L/R mic nối GND'],
          ['Robot tự khởi động lại khi servo chạy', 'Sụt nguồn 5V', 'Sạc đầy pin, thêm tụ; vẫn bị thì mua tăng áp 5V 3A cho servo'],
          ['Servo không chạy', 'Cắm ngược, thiếu cầu thiếc', 'Dây nâu ra cột 1; kiểm cầu 3→5 hàng G–J, dây 16U→3K'],
          ['Thiếc dính 2 hàng', 'Cầu thiếc lan', 'Hút thiếc, kiểm bằng VOM thang thông mạch giữa các hàng'],
          ['Cấu hình hỏng, robot không lên', 'Lưu sai chân', 'Rút cắm nguồn 3 lần liên tiếp (mỗi lần dưới 15 giây) để về mặc định'],
      ], [140, 150, 225], bold_first=True),
      Spacer(1, 8),
      Paragraph('Hình trong file chụp từ <b>so-do-mach.html</b> cùng thư mục. Firmware: DB-Robot (dbrobot.vn), miễn phí. Vỏ: Droid-E3D Cyberbrick Edition (MakerWorld).', SM)]

doc.build(S)
print('OK', OUT)
