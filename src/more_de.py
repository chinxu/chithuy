# -*- coding: utf-8 -*-
# ===================================================== ĐẢO LUYỆN ĐỀ
# Văn bản ngữ liệu do Claude viết mới (không trích tác phẩm có bản quyền), dạng câu hỏi theo các đề ôn KTGK/KTCK I của giáo viên.
PASSAGES = {}
DE = 'Đọc hiểu văn bản'

PASSAGES['p1'] = dict(title='Chiếc khăn len của bà', kind='Truyện ngắn', text='''Mùa đông năm ấy, gió bấc tràn về làm cả xóm co ro. Tôi mười hai tuổi, đang mê một đôi giày thể thao bày ở cửa hàng đầu ngõ. Tôi đã để dành được ba trăm nghìn đồng trong con lợn đất.

Chiều thứ bảy, tôi ôm con lợn đất định ra phố thì thấy bà ngồi bên bếp, đôi tay run run đan dở một chiếc khăn len màu đỏ. Mắt bà kém, cứ vài mũi lại phải dừng, đưa sát cuộn len lên gần mặt.

— Bà đan cho ai thế bà?

— Cho thằng cháu đích tôn của bà chứ ai. Đi học sớm, gió lùa vào cổ là ốm như chơi.

Tôi đứng lặng. Mấy hôm trước, tôi còn càu nhàu vì bà cứ bắt quàng chiếc khăn cũ đã sờn. Tôi đặt con lợn đất xuống bàn. Hôm ấy tôi không đi mua giày nữa. Tôi chạy ra hiệu thuốc đầu phố, mua cho bà một cặp kính lão.

Bà đeo kính vào, cười móm mém:

— Ôi chao, sáng rõ cả mắt! Thế này thì bà đan thêm cho cả cái mũ nữa.

Sáng thứ hai, tôi quàng chiếc khăn len đỏ đến trường. Gió vẫn lạnh, nhưng cổ tôi ấm lắm. Tôi biết có những món quà không mua được ở cửa hàng nào.''')

PASSAGES['p2'] = dict(title='Chợ quê ngày Tết', kind='Thơ năm chữ', text='''Sớm mai sương còn đọng
Mẹ gánh chợ qua cầu
Quang gánh kĩu kịt hát
Lá dong xanh một màu

Chợ quê thơm mùi bánh
Rộn ràng tiếng nói cười
Hoa đào như đốm lửa
Nhóm xuân lên khắp nơi

Con theo mẹ ra chợ
Mắt tròn xoe ngó nghiêng
Mẹ mua chi cũng ít
Chỉ mua đủ lòng hiền

Nay con đi xa mãi
Phố đông chẳng có cầu
Tết về con lại nhớ
Gánh hàng mẹ đi đâu?''')

PASSAGES['p3'] = dict(title='Hạt thóc', kind='Thơ bốn chữ', text='''Hạt thóc vàng ươm
Nằm trong lòng đất
Mưa dầm nắng gắt
Thóc vẫn kiên gan

Một sớm xuân sang
Thóc vươn mầm nhỏ
Lá xanh như cỏ
Trổ bông đồng xa

Bàn tay của cha
Cấy từng khóm mạ
Mồ hôi cha đổ
Cho hạt thóc vàng

Bát cơm con ăn
Thơm mùi đồng ruộng
Con ơi nhớ đừng
Bỏ phí hạt cơm''')

T_('de1', 'Đề 1 · Truyện "Chiếc khăn len của bà"', 'LD', 'de', DE,
   'Đọc kĩ văn bản truyện (nút Lý thuyết hoặc khung "Văn bản" trong mỗi câu) rồi trả lời các câu hỏi theo dạng đề kiểm tra: ngôi kể, số từ, phó từ, đề tài, ý nghĩa chi tiết, nghĩa của từ, thông điệp.',
   [('Văn bản', PASSAGES['p1']['text'])], ps='p1')
T = 'de1'
mcq(T, 'Truyện được kể theo ngôi thứ mấy?', ['Ngôi thứ nhất', 'Ngôi thứ hai', 'Ngôi thứ ba', 'Kết hợp ngôi thứ nhất và ngôi thứ ba'],
    'Người kể xưng "tôi", là cậu cháu trong truyện.')
tap(T, 'Chạm vào số từ trong câu.', 'Tôi đã để dành được ba trăm nghìn đồng trong con lợn đất.',
    ['Tôi', 'để dành', 'ba trăm nghìn', 'đồng', 'con lợn đất'], [2], '"Ba trăm nghìn" chỉ số lượng xác định, là số từ. "Đồng" là danh từ chỉ đơn vị.')
match(T, 'Nối chi tiết ở cột A với điều nó thể hiện ở cột B.', [('Bà run run đan khăn dù mắt kém', 'Tình thương bà dành cho cháu'), ('Cháu đặt con lợn đất xuống, không đi mua giày', 'Cháu thay đổi suy nghĩ'), ('Bà cười móm mém khi đeo kính', 'Niềm vui của bà khi được cháu quan tâm')],
      'Mỗi chi tiết nhỏ đều góp phần thể hiện tình cảm bà cháu.')
mcq(T, 'Đề tài của truyện là gì?', ['Tình cảm gia đình (bà và cháu)', 'Chiến tranh', 'Thiên nhiên miền núi', 'Tình bạn ở trường học'],
    'Truyện xoay quanh tình thương giữa người bà và đứa cháu.')
mcq(T, 'Chi tiết "Tôi đặt con lợn đất xuống bàn. Hôm ấy tôi không đi mua giày nữa." thể hiện điều gì?', ['Cậu bé nhận ra tình thương của bà, biết nghĩ cho bà', 'Cậu bé không còn thích giày', 'Cậu bé bị bà cấm đi chơi', 'Cậu bé làm vỡ con lợn đất'],
    'Thấy bà vất vả đan khăn cho mình, cậu bé xúc động và dùng tiền mua kính cho bà.')
sort(T, 'Các nhận định sau đúng hay sai?', ['Đúng', 'Sai'],
     ['Từ "đích tôn" chỉ cháu trai trưởng của dòng họ.', 'Từ "lặng" trong "Tôi đứng lặng" chỉ mặt nước phẳng lặng.', 'Phó từ "đã" trong "Tôi đã để dành được…" chỉ quan hệ thời gian.', 'Câu "Cổ tôi ấm lắm" có phó từ chỉ mức độ.'],
     [0, 1, 0, 0], '"Đứng lặng" là đứng yên, không nói vì xúc động. "Đã" chỉ thời gian; "lắm" chỉ mức độ.')
mcq(T, 'Câu "Tôi biết có những món quà không mua được ở cửa hàng nào." có ý nghĩa gì?', ['Tình yêu thương là món quà quý nhất, không mua được bằng tiền', 'Cửa hàng đầu ngõ đã đóng cửa', 'Cậu bé không đủ tiền mua quà', 'Chiếc khăn len rất đắt'],
    'Chiếc khăn bà đan chứa tình thương, không thứ hàng hoá nào thay được.')
mcq(T, 'Thông điệp của truyện là gì?', ['Hãy trân trọng, đáp lại tình yêu thương của người thân', 'Không nên để dành tiền', 'Mùa đông nên ở trong nhà', 'Nên mua giày thể thao thật đắt'],
    'Câu chuyện nhắc chúng ta biết quan tâm, biết ơn tình thương của ông bà, cha mẹ.')
mcq(T, 'Nhân vật "tôi" là người như thế nào?', ['Ban đầu vô tâm nhưng biết thay đổi, giàu tình cảm', 'Ích kỉ đến cuối truyện', 'Nóng nảy, hay cãi bà', 'Lười học'],
    'Từng càu nhàu vì khăn cũ, nhưng khi thấy bà đan khăn, cậu bé biết hối lỗi và quan tâm bà.')

T_('de2', 'Đề 2 · Thơ "Chợ quê ngày Tết"', 'LD', 'de', DE,
   'Đọc kĩ bài thơ rồi trả lời: thể thơ, vần, nhịp, biện pháp tu từ, nhân vật trữ tình, tình cảm, cảm xúc.',
   [('Văn bản', PASSAGES['p2']['text'])], ps='p2')
T = 'de2'
mcq(T, 'Bài thơ được viết theo thể thơ nào?', ['Năm chữ', 'Bốn chữ', 'Lục bát', 'Tự do'],
    'Mỗi dòng có năm tiếng, ví dụ "Sớm mai sương còn đọng".')
mcq(T, 'Nhân vật trữ tình trong bài thơ là ai?', ['Người con nhớ mẹ, nhớ chợ quê', 'Người mẹ', 'Người bán hoa đào', 'Cây cầu'],
    'Người con xưng "con", kể lại kỉ niệm theo mẹ đi chợ và nỗi nhớ khi đi xa.')
mcq(T, 'Câu "Hoa đào như đốm lửa" dùng biện pháp tu từ nào?', ['So sánh', 'Nhân hoá', 'Điệp ngữ', 'Nói giảm nói tránh'],
    'Từ "như" đối chiếu hoa đào với đốm lửa: màu đỏ rực, ấm áp của mùa xuân.')
tap(T, 'Chạm vào tiếng gieo vần với tiếng "cầu" ở khổ thơ đầu.', 'Sớm mai sương còn đọng / Mẹ gánh chợ qua cầu / Quang gánh kĩu kịt hát / Lá dong xanh một màu',
    ['đọng', 'hát', 'màu'], [2], '"Cầu" và "màu" là vần chân, gieo cách (dòng 2 và dòng 4).')
mcq(T, 'Hình ảnh "Quang gánh kĩu kịt hát" sử dụng biện pháp gì và có tác dụng gì?', ['Nhân hoá; gợi tiếng quang gánh vui tai như đang hát', 'So sánh; cho biết gánh hàng rất nặng', 'Nói quá; gánh hàng rất to', 'Liệt kê; kể các món hàng'],
    'Quang gánh "hát" như người: không khí chợ Tết rộn ràng.')
mcq(T, 'Dòng thơ "Chỉ mua đủ lòng hiền" gợi điều gì về người mẹ?', ['Mẹ tằn tiện, giản dị, hiền hậu', 'Mẹ mua rất nhiều đồ', 'Mẹ không thích đi chợ', 'Mẹ quên mua đồ Tết'],
    'Mẹ mua ít, nhưng tấm lòng hiền hậu của mẹ đủ đầy.')
sort(T, 'Các nhận định sau đúng hay sai?', ['Đúng', 'Sai'],
     ['Bài thơ gồm 4 khổ, mỗi khổ 4 dòng.', 'Bài thơ chỉ ngắt nhịp 2/3 ở tất cả các dòng.', 'Khổ cuối kết thúc bằng một câu hỏi.', 'Từ "kĩu kịt" là từ láy.'],
     [0, 1, 0, 0], 'Nhịp linh hoạt: "Hoa đào / như đốm lửa" (2/3), "Con theo mẹ / ra chợ" (3/2). Khổ cuối kết bằng câu hỏi tu từ.')
mcq(T, 'Câu hỏi "Gánh hàng mẹ đi đâu?" ở cuối bài thể hiện điều gì?', ['Nỗi nhớ mẹ, nhớ quê da diết khi người con đi xa', 'Người con muốn đi chợ ngay', 'Người con trách mẹ', 'Người con muốn bán hàng'],
    'Câu hỏi tu từ không cần trả lời, bộc lộ nỗi nhớ và tiếc thương những ngày xưa.')
mcq(T, 'Tình cảm chủ đạo của bài thơ là gì?', ['Tình yêu mẹ gắn với nỗi nhớ quê hương', 'Niềm vui đi chơi phố', 'Nỗi sợ mùa đông', 'Sự giận dỗi'],
    'Hình ảnh chợ quê, mẹ, ngày Tết hoà vào nhau trong nỗi nhớ của người con.')

T_('de3', 'Đề 3 · Thơ "Hạt thóc"', 'LD', 'de', DE,
   'Đọc kĩ bài thơ bốn chữ rồi trả lời: thể thơ, nhịp, vần, biện pháp tu từ, từ ngữ, thông điệp.',
   [('Văn bản', PASSAGES['p3']['text'])], ps='p3')
T = 'de3'
mcq(T, 'Bài thơ thuộc thể thơ nào?', ['Bốn chữ', 'Năm chữ', 'Lục bát', 'Bảy chữ'],
    'Mỗi dòng có bốn tiếng, ví dụ "Hạt thóc vàng ươm".')
mcq(T, 'Nhịp thơ chủ yếu của bài là gì?', ['2/2', '2/3', '3/2', '1/4'],
    'Ví dụ: "Hạt thóc / vàng ươm", "Nằm trong / lòng đất": nhịp 2/2 quen thuộc của thơ bốn chữ.')
mcq(T, 'Câu "Thóc vẫn kiên gan" dùng biện pháp gì?', ['Nhân hoá', 'So sánh', 'Điệp ngữ', 'Nói giảm nói tránh'],
    '"Kiên gan" là phẩm chất của con người, gán cho hạt thóc.')
tap(T, 'Chạm vào phó từ trong câu.', 'Mưa dầm nắng gắt / Thóc vẫn kiên gan', ['Mưa dầm', 'nắng gắt', 'Thóc', 'vẫn', 'kiên gan'], [3],
    '"Vẫn" là phó từ chỉ sự tiếp diễn, bổ sung cho "kiên gan".')
mcq(T, 'Câu "Lá xanh như cỏ" dùng biện pháp gì?', ['So sánh', 'Nhân hoá', 'Nói quá', 'Hoán dụ'],
    'Từ "như" đối chiếu lá lúa với cỏ.')
match(T, 'Nối mỗi khổ thơ với nội dung chính.', [('Khổ 1', 'Hạt thóc nằm trong đất, chịu mưa nắng'), ('Khổ 2', 'Thóc nảy mầm, lớn lên, trổ bông'), ('Khổ 3', 'Công sức của cha'), ('Khổ 4', 'Lời nhắc trân trọng hạt cơm')],
      'Bài thơ đi theo hành trình của hạt thóc, từ đất đến bát cơm.')
sort(T, 'Các nhận định sau đúng hay sai?', ['Đúng', 'Sai'],
     ['Hình ảnh "Mồ hôi cha đổ" nói về sự vất vả của người nông dân.', 'Bài thơ viết về đề tài chiến tranh.', 'Khổ cuối là lời nhắn nhủ của người cha với con.', '"Vàng ươm" là từ chỉ màu sắc.'],
     [0, 1, 0, 0], 'Đề tài là lao động, hạt gạo, gia đình; không phải chiến tranh.')
mcq(T, 'Thông điệp của bài thơ là gì?', ['Hãy trân trọng hạt gạo và công sức người lao động', 'Hãy trồng thật nhiều cỏ', 'Không nên ra đồng khi mưa', 'Hạt thóc không cần chăm sóc'],
    'Bát cơm thơm mùi đồng ruộng, có mồ hôi của cha: con đừng bỏ phí.')
