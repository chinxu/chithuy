# -*- coding: utf-8 -*-
# Ngân hàng câu hỏi Tiếng Việt 7 do giáo viên cung cấp (Excel + Word): 163 câu, 15 chủ đề, 4 mức độ.
# Trắc nghiệm giữ nguyên câu chữ, phương án, đáp án, giải thích. Tự luận thành dạng "open": học sinh viết,
# xem đáp án gợi ý, tự đánh giá. Phần "Kiến thức trọng tâm" lấy từ file Word.
import re, openpyxl, os

_HERE = os.path.dirname(os.path.abspath(__file__))
_XL = os.path.join(_HERE, 'data', 'ngan_hang_tv7.xlsx')
_DOC = os.path.join(_HERE, 'data', 'bo_cau_hoi.txt')

# mã chủ đề -> (khoá chủ đề, đảo, tên ngắn, vùng năng lực)
BANK = {
    '01': ('b01', 'D1', 'Trạng ngữ, mở rộng thành phần câu', 'Câu & từ loại'),
    '02': ('b02', 'D2', 'Nói giảm nói tránh', 'Biện pháp tu từ'),
    '03': ('b03', 'D3', 'Số từ', 'Câu & từ loại'),
    '04': ('b04', 'D3', 'Phó từ', 'Câu & từ loại'),
    '05': ('b05', 'D4', 'Ngữ cảnh, nghĩa của từ trong ngữ cảnh', 'Từ vựng'),
    '06': ('b06', 'D4', 'Dấu chấm lửng', 'Câu & từ loại'),
    '07': ('b07', 'D5', 'Từ ngữ địa phương', 'Từ vựng'),
    '08': ('b08', 'D6', 'Thành ngữ', 'Từ vựng'),
    '09': ('b09', 'D6', 'Nói quá', 'Biện pháp tu từ'),
    '10': ('b10', 'D7', 'Mạch lạc và liên kết', 'Đọc hiểu văn bản'),
    '11': ('b11', 'D7', 'Dấu chấm phẩy', 'Câu & từ loại'),
    '12': ('b12', 'D8', 'Thuật ngữ', 'Từ vựng'),
    '13': ('b13', 'D9', 'Yếu tố Hán Việt', 'Từ vựng'),
    '14': ('b14', 'LD', 'Từ láy', 'Từ vựng'),
    '15': ('b15', 'LD', 'Nghĩa của từ', 'Từ vựng'),
}
LV = {'Nhận biết': 1, 'Thông hiểu': 2, 'Vận dụng': 3, 'Vận dụng cao': 4}
FIXED = re.compile(r'(cả (hai|ba|bốn) (ý|phương án|từ|đáp án)|tất cả (các )?(ý|phương án)|đều (đúng|sai)|\b[ABCD] và [ABCD]\b|ý trên)', re.I)

def _theory():
    """Đọc 'Kiến thức trọng tâm' của từng chủ đề trong file Word (đã chuyển sang văn bản)."""
    out = {}
    if not os.path.exists(_DOC):
        return out
    txt = open(_DOC, encoding='utf-8').read()
    for m in re.finditer(r'CHỦ ĐỀ (\d+)\.(.*?)I\. Kiến thức trọng tâm\s*(.*?)II\. Câu hỏi', txt, re.S):
        body = m.group(3)
        items = [re.sub(r'\s+', ' ', b).strip() for b in re.split(r'\n-\s+', '\n' + body) if b.strip()]
        out['%02d' % int(m.group(1))] = items
    return out

_TH = _theory()
_rows = list(openpyxl.load_workbook(_XL, read_only=True)['Ngân hàng câu hỏi'].iter_rows(min_row=2, values_only=True))
_bai = {}
for r in _rows:
    if r and r[1]:
        _bai.setdefault(r[1].split('-')[1], r[2])

for code, (key, isl, short, area) in BANK.items():
    items = _TH.get(code, [])
    bai = _bai.get(code, '')
    TOPICS[key] = dict(name='Ôn luyện: ' + short, isl=isl, zone='on', area=area,
                       key=items[0] if items else short,
                       theory=[('Kiến thức trọng tâm', '\n'.join('• ' + i for i in items))] if items else [],
                       src=bai)

def _clean(s):
    return re.sub(r'[ \t]+', ' ', str(s or '')).strip()

for r in _rows:
    if not r or not r[1]:
        continue
    code = r[1].split('-')[1]
    key = BANK[code][0]
    lv = _clean(r[4]); kind = _clean(r[5])
    prompt = _clean(r[6]); expl = _clean(r[12])
    if kind == 'Trắc nghiệm':
        opts = [_clean(x) for x in r[7:11]]
        k = 'ABCD'.index(_clean(r[11]).upper()[0])
        ans = opts[k]
        rest = [o for i, o in enumerate(opts) if i != k]
        fixed = any(FIXED.search(o) for o in opts)
        if fixed:
            # giữ thứ tự gốc: đặt đáp án vào vị trí cũ (mcq() đặt đáp án ở đầu, nên lưu lại thứ tự)
            mcq(key, prompt, [ans] + rest, expl or 'Xem phần Kiến thức trọng tâm.')
            stored = [ans] + rest
            Q[-1]['fixedOrder'] = [stored.index(o) for o in opts]
        else:
            mcq(key, prompt, [ans] + rest, expl or 'Xem phần Kiến thức trọng tâm.')
    else:
        add(key, 'open', prompt, expl or 'Đối chiếu với đáp án gợi ý.', model=_clean(r[11]))
    Q[-1]['lv'] = LV.get(lv, 2)
    Q[-1]['tag'] = lv + ' · ' + BANK[code][2]
    Q[-1]['code'] = r[1]
