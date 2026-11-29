# Tạo PDF hướng dẫn lắp Wall-E (vỏ Droid-E3D, đồ có sẵn + 5 servo, firmware DB-Wall-E Custom GPIO)
# Chạy: python3 tao-pdf.py huong-dan-lap-walle.pdf   (ảnh lấy trong thư mục anh/ cạnh file này)
import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, Image, PageBreak, ListFlowable, ListItem, CondPageBreak)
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
SUB = ParagraphStyle('s', fontName='DVB', fontSize=13, leading=18, textColor=ACC, spaceAfter=8)
H1 = ParagraphStyle('h1', fontName='DVB', fontSize=18, leading=23, textColor=INK, spaceBefore=4, spaceAfter=6)
H2 = ParagraphStyle('h2', fontName='DVB', fontSize=12.5, leading=16, textColor=ACC, spaceBefore=10, spaceAfter=4)
P = ParagraphStyle('p', fontName='DV', fontSize=9.4, leading=13.4, textColor=BODY, spaceAfter=4)
SM = ParagraphStyle('sm', parent=P, fontSize=8, leading=11, textColor=MUTED)
CAPT = ParagraphStyle('cap', parent=SM, alignment=1)
CELL = ParagraphStyle('c', fontName='DV', fontSize=8.5, leading=11.2, textColor=BODY)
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
    c.drawString(40, 22, 'QBK-Robo Wall-E · vỏ Droid-E3D · đồ có sẵn + 5 servo · firmware DB-Wall-E Custom GPIO')
    c.drawRightString(555, 22, f'Trang {d.page}'); c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40,
                      title='QBK-Robo Wall-E · hướng dẫn lắp', author='QBK-Robo')
doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(40, 40, W, 762, id='f')], onPage=footer)])
S = []

# ---------- Bìa ----------
S += [Paragraph('QBK-Robo Wall-E', TITLE), Paragraph('Hướng dẫn lắp và hàn · vỏ Droid-E3D · đồ có sẵn + 5 servo', SUB),
      img('buoc-0.jpg', maxh=330), Spacer(1, 8),
      Paragraph('Robot Wall-E nói chuyện bằng giọng nói, chạy bằng 2 dải xích, tay và đầu cử động được. Khung in 3D theo bộ vỏ '
                '<b>Droid-E3D Cyberbrick Edition</b> (MakerWorld). Phần ruột dùng đồ anh đang có, chỉ mua thêm 5 servo. '
                'Phần mềm là firmware miễn phí <b>"DB-WALL-E Robot Big Custom GPIO"</b> của DB-Robot (dbrobot.vn, tác giả @hoanganhsell), '
                'nạp trên trang của họ và tự chọn chân sau khi nạp.', P),
      Paragraph('Tài liệu đi kèm trong thư mục <b>design/walle-do-co-san/</b>: <b>so-do-mach.html</b> (sơ đồ nối dây) và '
                '<b>lap-rap-3d.html</b> (mô hình 3D, bấm qua từng bước, xoay xem được). Ảnh 3D trong file này chụp từ mô hình đó. '
                'Mô hình vỏ là khối đơn giản theo sách Droid-E3D, không đúng từng chi tiết.', P),
      Spacer(1, 6),
      tbl(['Mục', 'Nội dung', 'Trang'], [
          ['1', 'Danh sách đồ', '2'], ['2', 'Sơ đồ nối dây và nguồn', '3–4'], ['3', 'Bảng chân, điền trang cấu hình', '5'],
          ['4', 'Nạp firmware', '6'], ['5', 'Lắp khung theo sách Droid-E3D', '6'], ['6', 'Các bước lắp và hàn (ảnh 3D)', '7–11'],
          ['7', 'Kiểm tra và xử lý sự cố', '12']], [40, 400, 75]),
      PageBreak()]

# ---------- 1. Danh sách đồ ----------
S += [Paragraph('1 · Danh sách đồ', H1),
      tbl(['Món', 'SL', 'Dùng vào', 'Tình trạng'], [
          ['ESP32-S3 N16R8 (board 20 chân/hàng)', '1', 'Bộ não, chạy firmware', 'Có · <b>tháo camera</b>'],
          ['Màn TFT 1.8" ST7735 128×160 (8 chân)', '1', 'Mặt trước (tấm FACE)', 'Có'],
          ['Mic INMP441', '1', 'Dưới nắp trên', 'Có'],
          ['Ampli MAX98357A + loa', '1+1', 'Vách trái', 'Có'],
          ['Cảm biến khoảng cách TOF050C (VL6180X)', '1', 'Mắt trái, thay HC-SR04 trong sách', 'Có'],
          ['Nút chạm TTP223', '1', 'Nắp trên', 'Có'],
          ['Mạch sạc V713 Type-C 2 in 1', '1', 'Sạc pin + tăng áp 5V', 'Có'],
          ['Pin 18650 + đế 2 pin song song', '2+1', 'Dưới sàn thân', 'Có'],
          ['Công tắc trượt', '1', 'Nắp sau', 'Có'],
          ['Đèn Edison', '2 (+1 dự phòng)', 'Lưng, 2 bóng nối tiếp', 'Có'],
          ['Tụ 470 µF 16V', '2', 'Sát VIN ampli · chỗ chia nguồn servo', 'Có'],
          ['Trở 100k', '2', 'Cầu chia đo pin', 'Có'],
          ['PCB lỗ 5×7, hàng chân cái, dây Dupont, ống co, keo nến', '—', 'Đế board, thanh nguồn', 'Có'],
          ['<b>Servo 360°</b> (cỡ 9g)', '2', 'Kéo 2 dải xích', '<b>Mua thêm</b>'],
          ['<b>Servo 180°</b> (cỡ 9g)', '3', '2 tay, 1 đầu gật', '<b>Mua thêm</b>'],
      ], [190, 60, 165, 100]),
      Spacer(1, 6),
      note('Không dùng', 'Camera OV3660 (firmware không hỗ trợ, tháo ra cất đi), SHT31, 2 motor N20, mạch MX1508, PCA9685. '
           'Các đế nhựa xanh dương "Cyberbrick supports" trong sách là đế riêng cho bộ Cyberbrick, không cần in.'),
      Spacer(1, 4),
      note('Đo vỏ trước', 'Pin 18650 dài 65 mm, to hơn pin 14500 trong sách. In xong thân thì đo lòng trong dưới sàn. '
           'Không vừa đế 2 pin thì dùng 1 pin.', WARN),
      PageBreak()]

# ---------- 2. Sơ đồ ----------
S += [Paragraph('2 · Sơ đồ nối dây', H1),
      Paragraph('Dây tín hiệu vẽ màu. Nhãn 3V3 là chân 3V3 của board, 5V là thanh 5V sau công tắc, GND nối chung. '
                'Chân 35, 36, 37 là của PSRAM, không cắm. Chân 0 và 20 để trống.', P),
      img('so-do-noi-day.jpg', maxh=640), PageBreak(),
      Paragraph('Nguồn', H1), img('so-do-nguon.jpg'), Spacer(1, 8),
      note('Trước khi hàn pin', 'Cắm sạc USB-C vào V713, đo 2 chấm "5V + −" ở cạnh trái bằng VOM phải ra khoảng 5V. '
           'Đúng thì 2 chấm "+ −" ở mép trên là chỗ hàn pin. Dây đỏ vào +, đen vào −.', WARN), Spacer(1, 4),
      note('5 servo ăn chung nguồn', 'Lúc 5 servo cùng giật, dòng có thể lên 2–3 A. Robot tự khởi động lại hoặc màn chớp khi servo chạy '
           'là V713 hoặc công tắc trượt không gánh nổi: khi đó mới mua mạch tăng áp 5V 3A riêng cho servo.', WARN), Spacer(1, 4),
      note('Đèn Edison nối tiếp', '+ bóng 1 vào 5V, − bóng 1 nối + bóng 2, − bóng 2 vào GND, không cần trở. Thử trước bằng 2 pin tiểu (3V): '
           'sáng rõ là bóng 3V, nối tiếp như trên. Chỉ le lói là bóng 5V, nối thẳng từng bóng vào 5V.'),
      PageBreak()]

# ---------- 3. Bảng chân ----------
S += [Paragraph('3 · Bảng chân', H1),
      tbl(['Module', 'Chân module', 'Nối tới'], [
          ['Mic INMP441', 'WS / SCK / SD', 'GPIO4 / GPIO5 / GPIO6'], ['', 'L/R · VDD · GND', 'GND · 3V3 · GND'],
          ['Ampli MAX98357A', 'DIN / BCLK / LRC', 'GPIO7 / GPIO15 / GPIO16'], ['', 'VIN · GND', '5V (tụ 470 µF sát chân) · GND'],
          ['Màn TFT 1.8" ST7735', 'SCL / SDA / RST', 'GPIO9 / GPIO10 / GPIO11'], ['', 'DC / CS / BLK', 'GPIO12 / GPIO13 / GPIO14'], ['', 'VDD · GND', '3V3 · GND'],
          ['TOF050C', 'SDA / SCL', 'GPIO38 / GPIO39'], ['', 'VIN · GND · INT · SHUT', '3V3 · GND · trống · trống'],
          ['Nút chạm TTP223', 'I/O · VCC · GND', 'GPIO17 · 3V3 · GND'],
          ['Đo pin', 'cầu 100k/100k: trên / giữa / dưới', 'pin + / GPIO8 / GND'],
          ['Servo bánh trái / phải (360°)', 'dây cam', 'GPIO1 / GPIO2'],
          ['Servo tay trái / tay phải / đầu (180°)', 'dây cam', 'GPIO42 / GPIO41 / GPIO40'],
          ['5 servo', 'dây đỏ · dây nâu', 'thanh 5V · thanh GND'],
          ['ESP32-S3', '5V · GND', 'thanh 5V · thanh GND'],
      ], [170, 155, 190], bold_first=True),
      Paragraph('Điền vào trang cấu hình firmware', H2),
      Paragraph('Nạp xong, robot phát wifi riêng. Điện thoại vào wifi đó, mở trình duyệt gõ <b>192.168.4.1:8080</b> '
                '(robot đã từng vào wifi nhà thì gõ IP-của-robot:8080), điền theo bảng, lưu rồi khởi động lại. '
                'Tên mục trên trang có thể ghi khác một chút, chọn theo ý nghĩa.', P),
      tbl(['Nhóm', 'Mục', 'Chọn / điền'], [
          ['Mic', 'WS / SCK / SD', '4 / 5 / 6'], ['Loa', 'DIN / BCLK / LRC', '7 / 15 / 16'],
          ['Màn hình', 'Chip · kích thước', 'ST7735 · 128×160'], ['Màn hình', 'SCL / SDA / RST / DC / CS / BLK', '9 / 10 / 11 / 12 / 13 / 14'],
          ['Cảm biến', 'Loại · SDA / SCL', 'TOF VL6180X · 38 / 39'], ['Nút chạm', 'Chân', '17'],
          ['Servo', 'Bánh trái / bánh phải', '1 / 2'], ['Servo', 'Tay trái / tay phải / đầu', '42 / 41 / 40'],
          ['Pin', 'Chân đo pin', '8'], ['HC-SR04 · thẻ SD · LED WS2812', '—', 'không dùng'],
      ], [150, 200, 165]),
      Spacer(1, 6),
      note('Màn sai màu hoặc lệch mép', 'đổi tùy chọn đảo màu, RGB/BGR, xoay màn trong trang cấu hình (nếu có), lưu và thử lại.'), Spacer(1, 4),
      note('% pin lệch', 'firmware tính theo biến trở 104 có chỉnh. Dùng 2 trở 100k cố định thì con số có thể lệch. Muốn đúng thì mua 1 biến trở 104 thay vào.'),
      PageBreak()]

# ---------- 4. Nạp firmware + 5. Lắp khung ----------
S += [Paragraph('4 · Nạp firmware', H1),
      bullets(['Tháo cáp camera khỏi board. Board chưa cắm module nào.',
               'Cắm board vào máy tính bằng cáp USB truyền được dữ liệu, cổng COM của board. Máy chưa nhận cổng thì cài driver CH340 (trang firmware có link).',
               'Mở <b>dbrobot.vn/firmware.html</b> bằng Chrome, Edge hoặc Cốc Cốc, chọn bản <b>"DB-WALL-E Robot Big Custom GPIO"</b>, bấm <b>Kết nối &amp; Cài firmware</b>, chọn cổng COM, chờ chạy tới 100%.',
               'Bấm nút RST trên board. Điện thoại vào wifi robot phát ra, mở <b>192.168.4.1:8080</b>, điền chân theo bảng ở mục 3, lưu, khởi động lại.',
               'Cài wifi nhà và tài khoản nói chuyện theo hướng dẫn hiện trên màn hoặc trên trang dbrobot.vn.']),
      note('Nạp lại sau này', 'Luôn gạt công tắc nguồn pin TẮT khi cắm USB vào máy tính. Không cấp cùng lúc 5V từ pin và từ USB.', WARN),
      Spacer(1, 10),
      Paragraph('5 · Lắp khung theo sách Droid-E3D', H1),
      Paragraph('Phần nhựa và ốc lắp đúng theo sách gốc của bộ vỏ. Chỉ thay những chỗ dưới đây:', P),
      tbl(['Trang trong sách', 'Làm theo sách', 'Thay đổi cho bản này'], [
          ['Glued Parts', 'Dán keo các chi tiết', 'Giữ nguyên'],
          ['Wheels Assembly', 'Bánh trên, bánh trước, bánh sau, bánh răng lớn', 'Giữ nguyên'],
          ['Motors Assembly', 'Servo 360° PG002 kéo bánh răng', 'Dùng servo 360° của anh (cùng cỡ 9g). Dây cam: trái → GPIO1, phải → GPIO2'],
          ['Top Wheels / Body', 'Ráp thân, mặt FACE, nắp sau', 'Không in đế xanh Cyberbrick. Khoét ô kính cho màn 1.8" ở FACE nếu mẫu chưa có'],
          ['Track System', 'Lắp xích, chỉnh độ căng', 'Giữ nguyên, làm sau cùng'],
          ['Arms Assembly', 'Servo 180° PG001 cho tay', 'Servo 180° của anh. Trái → GPIO42, phải → GPIO41'],
          ['Head Assembly', 'Servo đầu + cảm biến HC-SR04 ở 2 mắt', 'Servo 180° gật → GPIO40. TOF050C đặt ở mắt trái, chèn xốp cho chặt'],
          ['Cyberbrick Components', 'Mạch thu, module công tắc, pin 14500 7,4V', 'Bỏ hết, thay bằng ESP32 + V713 + 2 pin 18650 (mục 6)'],
      ], [105, 170, 240], bold_first=True),
      Spacer(1, 6),
      note('Cần servo', 'Sách dặn: bật nguồn cho servo về giữa rồi mới bắt vít cần servo. Làm vậy với 2 tay và đầu.'),
      PageBreak()]

# ---------- 6. Các bước ----------
STEPS = [
    ('Bước 1 · Tháo camera, nạp firmware', 'buoc-1.jpg', [
        'Gỡ cáp camera khỏi khe trên board, cất đi. Chân 4–18 sẽ dùng cho mic, loa, màn.',
        'Nạp firmware và điền trang cấu hình như mục 4.']),
    ('Bước 2 · Hàn PCB lỗ và thanh nguồn', 'buoc-2.jpg', [
        'Hàn 2 hàng chân cái lên tấm PCB 5×7 để board cắm vào, rút ra được khi cần nạp lại.',
        'Mép phải hàn 1 dải dây đồng làm <b>thanh 5V</b> (đỏ), mép trái làm <b>thanh GND</b> (đen).',
        'Nối thanh 5V vào chân <b>5V</b> của board, thanh GND vào chân <b>GND</b>.',
        'Bắt PCB vào sàn thân bằng ốc M2 hoặc keo nến.']),
    ('Bước 3 · Nguồn: pin, V713, công tắc', 'buoc-3.jpg', [
        'Đo V713 trước (mục 2). 2 pin 18650 song song nằm dưới sàn, dây vào 2 chấm <b>+ −</b> mép trên V713.',
        'Ngõ ra 5V của V713 → <b>công tắc trượt</b> (bắt ở nắp sau) → thanh 5V. GND của V713 nối thẳng thanh GND.',
        'Đặt V713 sát nắp sau, khoét lỗ cho cổng USB-C để sạc khi đã đóng vỏ.',
        'Tụ 470 µF hàn ngang thanh 5V–GND, chỗ sẽ chia dây đỏ của servo (chân dài của tụ vào 5V).',
        'Cầu chia 100k/100k: đầu trên vào pin +, đầu dưới GND, điểm giữa vào <b>GPIO8</b>.']),
    ('Bước 4 · Màn TFT 1.8" ở mặt trước', 'buoc-4.jpg', [
        'Màn đặt sau ô kính ở tấm FACE, cố định bằng keo nến 4 góc.',
        '6 dây: SCL → <b>9</b>, SDA → <b>10</b>, RST → <b>11</b>, DC → <b>12</b>, CS → <b>13</b>, BLK → <b>14</b> (đúng thứ tự chân trên màn).',
        'VDD → 3V3, GND → GND. Nối xong cắm USB thử: màn phải lên hình.']),
    ('Bước 5 · Mic, ampli, loa', 'buoc-5.jpg', [
        '<b>Mic INMP441</b> dán dưới nắp trên, lỗ mic hướng lên. WS → <b>4</b>, SCK → <b>5</b>, SD → <b>6</b>, L/R → GND, VDD → 3V3.',
        '<b>Ampli MAX98357A</b> trên vách trái. DIN → <b>7</b>, BCLK → <b>15</b>, LRC → <b>16</b>. VIN → 5V, tụ 470 µF sát chân VIN–GND. GAIN và SD để trống.',
        '<b>Loa</b> áp vách trái, khoan vài lỗ 2–3 mm cho tiếng thoát ra. Mic và loa cách xa nhau để đỡ hú.',
        'Cắm USB thử: chạm nút hoặc gọi robot, nói chuyện được là đúng.']),
    ('Bước 6 · TOF050C và nút chạm', 'buoc-6.jpg', [
        '<b>TOF050C</b> trong mắt trái (chỗ sách đặt HC-SR04), mặt cảm biến nhìn thẳng ra trước.',
        'SDA → <b>38</b>, SCL → <b>39</b>, VIN → 3V3, GND → GND. Dây đi dọc cổ, chừa dư cho đầu gật.',
        '<b>Nút chạm TTP223</b> dán mặt trong nắp trên (chạm qua lớp nhựa mỏng được) hoặc khoét lỗ. I/O → <b>17</b>, VCC → 3V3.']),
    ('Bước 7 · 2 servo 360° kéo xích', 'buoc-7.jpg', [
        'Lắp như trang "Motors Assembly" của sách, dùng servo 360° của anh.',
        'Dây cam: bánh trái → <b>GPIO1</b>, bánh phải → <b>GPIO2</b>. Dây đỏ vào thanh 5V, dây nâu vào thanh GND.',
        'Đứng yên mà xích vẫn bò chậm thì chỉnh điểm dừng của servo (vít nhỏ trên thân nếu có) hoặc trong trang cấu hình.']),
    ('Bước 8 · Servo 2 tay và đầu gật', 'buoc-8.jpg', [
        'Servo tay lắp như trang "Arms Assembly": tay trái → <b>GPIO42</b>, tay phải → <b>GPIO41</b>.',
        'Servo đầu lắp như trang "Head Assembly", trục nằm ngang để đầu gật lên xuống: tín hiệu → <b>GPIO40</b>.',
        'Bật nguồn cho servo về giữa, <b>sau đó mới bắt vít cần servo</b>.',
        '5 dây đỏ hàn chụm vào thanh 5V, 5 dây nâu vào thanh GND.']),
    ('Bước 9 · Đèn Edison, đóng vỏ', 'buoc-9.jpg', [
        '2 đèn Edison ở lưng, nối tiếp: + bóng 1 vào 5V, − bóng 1 nối + bóng 2, − bóng 2 vào GND.',
        'Gom dây bằng dây rút, chừa dư ở cổ cho đầu gật và ở 2 vách cho tay.',
        'Đóng nắp trên, nắp sau (chừa lỗ USB-C của V713). Lắp xích, chỉnh độ căng như trang "Track System".',
        'Bật công tắc: màn lên, robot chào là xong.']),
]
S += [Paragraph('6 · Các bước lắp và hàn', H1),
      Paragraph('Mỗi bước: đồ lắp ở bước đó hiện rõ và có nhãn, đồ các bước trước hiện mờ. Lắp xong bước nào thử bước đó, '
                'mỗi lần cắm thêm thì rút USB và tắt công tắc.', P)]
for i, (t, im, items) in enumerate(STEPS):
    blk = [Paragraph(t, H2), img(im, maxh=228), Spacer(1, 4), bullets(items), Spacer(1, 8)]
    S.append(CondPageBreak(360)); S.append(KeepTogether(blk))

# ---------- 7. Sự cố ----------
S += [PageBreak(), Paragraph('7 · Kiểm tra và xử lý sự cố', H1),
      tbl(['Hiện tượng', 'Nguyên nhân hay gặp', 'Cách xử lý'], [
          ['Máy tính không thấy cổng COM', 'Cáp chỉ sạc, chưa có driver, cắm nhầm cổng', 'Đổi cáp, cài driver CH340, thử cổng USB-C còn lại'],
          ['Màn trắng hoặc đen', 'Sai chân hoặc sai chip trong trang cấu hình', 'Kiểm lại 6 dây tím, chọn đúng ST7735 128×160'],
          ['Màn lên nhưng sai màu, lệch mép', 'Kiểu màn khác chuẩn', 'Đổi đảo màu, RGB/BGR, xoay trong trang cấu hình'],
          ['Không nghe được, không nói được', 'Đảo WS/SCK, L/R mic để hở', 'Kiểm 4/5/6 và 7/15/16, L/R mic nối GND'],
          ['Loa rè, robot hú', 'Mic sát loa, thiếu tụ VIN', 'Tách mic xa loa, thêm tụ 470 µF sát VIN ampli'],
          ['Robot tự khởi động lại khi servo chạy', 'Sụt nguồn 5V', 'Sạc đầy pin, kiểm tụ ở thanh 5V; vẫn bị thì mua tăng áp 5V 3A riêng cho servo'],
          ['Servo giật lúc bật nguồn', 'Chưa có tín hiệu, hoặc cắm nhầm chân 0/20', 'Bình thường nếu chỉ giật 1 lần; kiểm lại chân 1, 2, 40–42'],
          ['Xích bò khi đứng yên', 'Điểm dừng servo 360° lệch', 'Chỉnh vít điểm dừng hoặc trong trang cấu hình'],
          ['Không đo được khoảng cách', 'Đảo SDA/SCL, chọn sai loại TOF', 'SDA 38, SCL 39, chọn VL6180X'],
          ['Cấp pin mà board không sáng', 'Chân 5V chưa nối vào mạch', 'Xem mặt board gần 2 cổng USB-C có cặp chấm hàn "IN-OUT" không, hàn nối lại'],
      ], [140, 170, 205], bold_first=True),
      Spacer(1, 8),
      Paragraph('Firmware: "DB-WALL-E Robot Big Custom GPIO", DB-Robot (dbrobot.vn), tác giả @hoanganhsell, miễn phí. '
                'Bộ vỏ: Droid-E3D Cyberbrick Edition (makerworld.com/en/models/1805594). Tên các trang sách nhắc ở mục 5 là của bộ vỏ đó.', SM)]

doc.build(S)
print('OK', OUT)
