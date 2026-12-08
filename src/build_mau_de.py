# File Excel mẫu để giáo viên nhập đề kiểm tra (assets/mau/mau_de_kiem_tra.xlsx)
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'mau', 'mau_de_kiem_tra.xlsx')
HEAD = ['Loại', 'Câu hỏi / Yêu cầu', 'Ngữ liệu', 'A', 'B', 'C', 'D', 'E', 'F', 'Đáp án', 'Điểm', 'Giải thích']
W = [8, 46, 46, 26, 26, 26, 26, 18, 18, 22, 8, 36]
VB = ('Sân trường em có một cây bàng già. Mùa đông, cây trút hết lá, chỉ còn những cành khẳng khiu vươn lên bầu trời xám. '
      'Vậy mà sang xuân, những chồi non xanh mướt lại nhú lên, lấm tấm như ngàn ngọn nến nhỏ.\n'
      'Hè đến, tán bàng xòe rộng như chiếc ô khổng lồ che mát cho chúng em. Mỗi giờ ra chơi, ba bạn nhóm em lại ngồi dưới gốc cây, '
      'kể cho nhau nghe đủ thứ chuyện. Cây bàng lặng lẽ nghe, thỉnh thoảng lại xào xạc như muốn góp lời.')
ROWS = [
 ['VB', 'Cây bàng sân trường', VB, '', '', '', '', '', '', '', '', 'Văn bản do giáo viên tự viết (ví dụ)'],
 ['TN', 'Đoạn văn trên được kể theo ngôi thứ mấy?', '', 'Ngôi thứ nhất', 'Ngôi thứ hai', 'Ngôi thứ ba', 'Kết hợp ngôi thứ nhất và ngôi thứ ba', '', '', 'A', 0.5, 'Người kể xưng "em", là ngôi thứ nhất.'],
 ['TN', 'Từ nào sau đây là từ láy?', '', 'khẳng khiu', 'chồi non', 'bầu trời', 'giờ ra chơi', '', '', 'A', 0.5, '"Khẳng khiu" lặp lại âm đầu "kh".'],
 ['DS', 'Đọc các nhận định sau, chọn Đúng hoặc Sai.', '', 'Câu "Cây bàng lặng lẽ nghe" có biện pháp nhân hóa.', 'Văn bản viết theo thể thơ năm chữ.', 'Tán bàng được so sánh với chiếc ô khổng lồ.', 'Văn bản kể về một chuyến đi chơi xa.', '', '', 'Đ, S, Đ, S', 1, 'Ý a và c đúng; văn bản là văn xuôi, kể về cây bàng ở sân trường.'],
 ['TLN', 'Tìm số từ trong câu sau.', 'Ba bạn nhóm em lại ngồi dưới gốc cây.', '', '', '', '', '', '', 'ba | Ba', 0.5, 'Số từ "ba" chỉ số lượng.'],
 ['NOI', 'Nối biện pháp tu từ (cột trái) với ví dụ phù hợp (cột phải).', '', 'So sánh = Tán bàng xòe rộng như chiếc ô', 'Nhân hóa = Cây bàng lặng lẽ nghe', 'Liệt kê = Kể đủ thứ chuyện: chuyện học, chuyện nhà, chuyện bạn', '', '', '', '', 1, ''],
 ['TL', 'Nêu tác dụng của biện pháp nhân hóa trong câu: "Cây bàng lặng lẽ nghe, thỉnh thoảng lại xào xạc như muốn góp lời."', '', '', '', '', '', '', '', 'Làm cây bàng trở nên gần gũi như một người bạn; thể hiện tình cảm gắn bó của các bạn nhỏ với cây bàng và sân trường.', 1, 'Nêu đúng 2 ý: 1 điểm; 1 ý: 0,5 điểm.'],
]
GUIDE = [
 ('Cách dùng', 'Mỗi dòng ở trang "De_kiem_tra" là một câu hỏi. Giữ nguyên dòng tiêu đề. Xóa các dòng ví dụ rồi nhập câu hỏi của thầy cô. Muốn xuống dòng trong một ô: bấm Alt + Enter.'),
 ('VB', 'Văn bản / ngữ liệu dùng chung. Cột "Câu hỏi" ghi tên văn bản, cột "Ngữ liệu" dán nội dung văn bản, cột "Giải thích" có thể ghi nguồn. Các câu bên dưới dùng văn bản này cho tới khi gặp dòng VB mới. Dòng VB không tính điểm.'),
 ('TN', 'Trắc nghiệm một đáp án đúng. Các lựa chọn ở cột A, B, C, D (thêm E, F nếu cần). Cột "Đáp án" ghi một chữ cái: A, B, C…'),
 ('DS', 'Đúng / Sai. Mỗi ý a, b, c, d ghi ở cột A, B, C, D (2–6 ý). Cột "Đáp án" ghi lần lượt Đ hoặc S, cách nhau bằng dấu phẩy, ví dụ: Đ, S, Đ, S. Mỗi ý đúng được điểm chia đều (có thể đổi sang cách chấm 0,1 – 0,25 – 0,5 – 1 trên web).'),
 ('TLN', 'Trả lời ngắn (một từ, một cụm từ, một số). Cột "Đáp án" ghi các cách trả lời được chấp nhận, cách nhau bằng dấu |. Web chấm không phân biệt chữ hoa, chữ thường và bỏ khoảng trắng thừa.'),
 ('NOI', 'Nối cột. Mỗi ô A, B, C… ghi một cặp theo dạng: vế trái = vế phải (2–6 cặp). Web tự đảo thứ tự cột phải khi học sinh làm. Mỗi cặp nối đúng được điểm chia đều.'),
 ('TL', 'Tự luận. Cột "Đáp án" ghi đáp án gợi ý hoặc hướng dẫn chấm. Học sinh viết bài trên web, thầy cô chấm điểm câu này trong mục Kết quả.'),
 ('Ngữ liệu', 'Ở các dòng câu hỏi (không phải VB), cột "Ngữ liệu" dùng cho câu trích riêng của câu đó (một câu thơ, một câu văn). Để trống nếu không cần.'),
 ('Điểm', 'Ghi số điểm của câu, dùng dấu phẩy hoặc dấu chấm (0,5 hoặc 0.5). Để trống thì web chia đều phần điểm còn lại cho đủ 10 điểm. Tổng điểm khác 10 thì web quy đổi về thang 10.'),
]
def main():
    wb = Workbook(); ws = wb.active; ws.title = 'De_kiem_tra'
    thin = Side(style='thin', color='D0D7DE'); bd = Border(left=thin, right=thin, top=thin, bottom=thin)
    ws.append(HEAD)
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1CB0F6')
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = bd
    for r in ROWS: ws.append(r)
    for i, w in enumerate(W): ws.column_dimensions[chr(65 + i)].width = w
    for row in ws.iter_rows(min_row=2, max_row=200, max_col=len(HEAD)):
        for c in row: c.alignment = Alignment(vertical='top', wrap_text=True); c.border = bd
    for r in range(2, len(ROWS) + 2):
        ws.cell(r, 1).font = Font(bold=True, color='1F6FEB')
        if ws.cell(r, 1).value == 'VB':
            for c in ws[r]: c.fill = PatternFill('solid', fgColor='FFF4D6')
    ws.row_dimensions[1].height = 26; ws.row_dimensions[2].height = 120
    ws.freeze_panes = 'B2'
    dv = DataValidation(type='list', formula1='"VB,TN,DS,TLN,NOI,TL"', allow_blank=True, showErrorMessage=True,
                        errorTitle='Loại câu chưa đúng', error='Chọn một trong: VB, TN, DS, TLN, NOI, TL')
    ws.add_data_validation(dv); dv.add('A2:A500')
    g = wb.create_sheet('Huong_dan')
    g.append(['Mục', 'Hướng dẫn'])
    for c in g[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='58CC02')
    for k, v in GUIDE: g.append([k, v])
    g.column_dimensions['A'].width = 12; g.column_dimensions['B'].width = 110
    for row in g.iter_rows(min_row=2):
        row[0].font = Font(bold=True); row[0].alignment = Alignment(vertical='top')
        row[1].alignment = Alignment(wrap_text=True, vertical='top')
    os.makedirs(os.path.dirname(OUT), exist_ok=True); wb.save(OUT); print('ok', OUT)
if __name__ == '__main__': main()
