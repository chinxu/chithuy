# -*- coding: utf-8 -*-
# ===================================================== ĐẢO 2 · KHÚC NHẠC TÂM HỒN
T_('k2', 'Thơ bốn chữ và thơ năm chữ', 'D2', 'tri', KT,
   'Thơ bốn chữ, năm chữ gọi tên theo số chữ trong mỗi dòng. Vần thường đặt ở cuối dòng (vần chân), gieo liền, cách hoặc hỗn hợp. Thơ bốn chữ thường ngắt nhịp 2/2; thơ năm chữ thường ngắt nhịp 2/3 hoặc 3/2.',
   [('Khái niệm', 'Thơ bốn chữ và thơ năm chữ là những thể thơ được gọi tên theo số chữ (tiếng) trong mỗi dòng. Số dòng trong bài không hạn chế; có thể chia khổ hoặc không.'),
    ('Vần', 'Vần thường đặt ở cuối dòng, gọi là vần chân. Vần liền: gieo liên tiếp. Vần cách: gieo cách quãng. Vần hỗn hợp: phối hợp nhiều kiểu gieo vần trong một bài.'),
    ('Nhịp', 'Thơ bốn chữ thường ngắt nhịp 2/2. Thơ năm chữ thường ngắt nhịp 2/3 hoặc 3/2. Nhịp cũng có thể ngắt linh hoạt, phù hợp với cảm xúc.'),
    ('Đặc điểm khác', 'Gần gũi với đồng dao, vè; thích hợp kể chuyện; hình ảnh dung dị, gần gũi.')])
T = 'k2'
fill(T, 'Điền từ còn thiếu.', 'Thơ bốn chữ, năm chữ được gọi tên theo số [...] trong mỗi dòng thơ.', ['chữ (tiếng)', 'khổ thơ', 'vần', 'câu'],
     'Tên thể thơ dựa vào số chữ (tiếng) của mỗi dòng.')
mcq(T, 'Nhận định nào ĐÚNG về thơ bốn chữ, năm chữ?', ['Số dòng không hạn chế, có thể chia khổ hoặc không', 'Mỗi bài bắt buộc có đúng 4 khổ', 'Không được gieo vần', 'Chỉ dùng để viết về chiến tranh'],
    'SGK: số lượng dòng trong mỗi bài không hạn chế; bài thơ có thể chia khổ hoặc không.')
match(T, 'Nối mỗi kiểu vần với cách gieo.', [('Vần liền', 'Gieo liên tiếp ở các dòng kề nhau'), ('Vần cách', 'Gieo cách quãng'), ('Vần hỗn hợp', 'Phối hợp nhiều kiểu gieo vần'), ('Vần chân', 'Vần đặt ở cuối dòng thơ')],
      'Vần chân nói về vị trí (cuối dòng); vần liền, cách, hỗn hợp nói về cách gieo.')
match(T, 'Nối thể thơ với cách ngắt nhịp thường gặp.', [('Thơ bốn chữ', 'Nhịp 2/2'), ('Thơ năm chữ', 'Nhịp 2/3 hoặc 3/2')],
      'Đây là nhịp thường gặp; nhà thơ có thể ngắt linh hoạt theo cảm xúc.')
mcq(T, 'Đọc dòng thơ "Tuổi xuân đang độ". Dòng thơ có mấy tiếng, ngắt nhịp ra sao?', ['4 tiếng, nhịp 2/2', '5 tiếng, nhịp 2/3', '4 tiếng, nhịp 1/3', '6 tiếng, nhịp 3/3'],
    '"Tuổi xuân / đang độ": bốn tiếng, ngắt 2/2, đúng nhịp thường gặp của thơ bốn chữ.', text='Tuổi xuân đang độ\n(Nguyễn Khoa Điềm, Đồng dao mùa xuân)')
mcq(T, 'Thơ bốn chữ, năm chữ gần gũi với thể loại dân gian nào?', ['Đồng dao, vè', 'Truyện cổ tích', 'Tục ngữ', 'Chèo'],
    'Đồng dao thường làm theo thể bốn chữ hoặc năm chữ; vè có hình thức văn vần, mỗi dòng bốn hoặc năm chữ.')
sort(T, 'Xếp các dòng thơ theo số tiếng.', ['Bốn chữ', 'Năm chữ'],
     ['Có một người lính', 'Xa nhà đã mấy năm', 'Ba lô con cóc', 'Mọc giữa dòng sông xanh', 'Cái cười hiền lành', 'Bóng chiều toả ra nhanh'],
     [0, 1, 0, 1, 0, 1], 'Đếm số tiếng của từng dòng: 4 tiếng hay 5 tiếng.')
tap(T, 'Chạm vào tiếng cuối dòng gieo vần với tiếng "lửa".', 'Có một người lính / Đi vào núi xanh / Những năm máu lửa / Một ngày hoà bình / Anh không về nữa.',
    ['lính', 'xanh', 'bình', 'nữa'], [3],
    '"lửa" và "nữa" cùng vần, ở cuối dòng 3 và dòng 5. Cặp "lính – bình" cũng là vần chân.')
mcq(T, 'Hình ảnh trong thơ bốn chữ, năm chữ thường có đặc điểm gì?', ['Dung dị, gần gũi', 'Kì ảo, xa lạ', 'Toàn thuật ngữ khoa học', 'Chỉ dùng từ Hán Việt'],
    'SGK: thơ bốn chữ, năm chữ thích hợp kể chuyện; hình ảnh thường dung dị, gần gũi.')
chat(T, 'Bạn Hà nói: "Thơ năm chữ thì bắt buộc dòng nào cũng ngắt nhịp 2/3."', 'Em trả lời Hà thế nào?',
     ['Không bắt buộc, nhịp có thể ngắt linh hoạt theo cảm xúc', 'Đúng, không có ngoại lệ', 'Sai, thơ năm chữ luôn ngắt 1/4', 'Thơ năm chữ không có nhịp'],
     'Nhịp 2/3 hoặc 3/2 là thường gặp, nhưng nhà thơ có thể ngắt linh hoạt cho phù hợp cảm xúc.')

# ---------------- Đồng dao mùa xuân
T_('v2a', 'Đồng dao mùa xuân (Nguyễn Khoa Điềm)', 'D2', 'vb', VB,
   'Bài thơ bốn chữ kể về một người lính trẻ ra trận "những năm máu lửa", hi sinh và không trở về. Người lính hiện lên giản dị, hiền lành, hoá thân vào núi rừng, mùa xuân đất nước.',
   [('Tác giả', 'Nguyễn Khoa Điềm sinh năm 1943, quê ở Huế. Thơ ông thể hiện tình yêu quê hương, đất nước với nhiều suy tư sâu sắc. Tác phẩm: Đất ngoại ô, Mặt đường khát vọng, Ngôi nhà có ngọn lửa ấm.'),
    ('Thể thơ', 'Thơ bốn chữ, nhịp chủ yếu 2/2 gợi giọng đồng dao; vần chân (lính – bình, lửa – nữa…). Khổ đầu có 5 dòng, các khổ khác 4 dòng.'),
    ('Hình ảnh người lính', 'Còn rất trẻ ("chưa một lần yêu", "còn mê thả diều"); giản dị (ba lô con cóc, tấm áo màu xanh); hiền lành (cái cười hiền lành); hoà vào thiên nhiên (mắt như suối biếc, vai đầy núi non).'),
    ('Tình cảm', 'Đồng đội và nhân dân thương nhớ, biết ơn người lính đã hi sinh tuổi xuân cho mùa xuân đất nước.')])
T = 'v2a'
mcq(T, 'Bài thơ "Đồng dao mùa xuân" viết theo thể thơ nào?', ['Bốn chữ', 'Năm chữ', 'Lục bát', 'Tự do'],
    'Mỗi dòng có bốn tiếng, ví dụ: "Có một người lính".')
mcq(T, 'Bài thơ kể câu chuyện về ai?', ['Một người lính trẻ ra trận và hi sinh', 'Một em bé chơi đồng dao', 'Một người mẹ chờ con', 'Một người nông dân ra đồng'],
    'Bài thơ như câu chuyện về cuộc đời người lính: ra trận, hi sinh, mãi ở lại với núi rừng.')
mcq(T, 'Câu "Anh không về nữa" dùng biện pháp tu từ gì?', ['Nói giảm nói tránh', 'So sánh', 'Nói quá', 'Liệt kê'],
    'Nói "không về nữa" thay cho "đã hi sinh" để giảm nỗi đau thương.')
tap(T, 'Chạm vào các chi tiết cho thấy người lính còn rất trẻ.', 'Có một người lính / Chưa một lần yêu / Cà phê chưa uống / Còn mê thả diều',
    ['Có một người lính', 'Chưa một lần yêu', 'Cà phê chưa uống', 'Còn mê thả diều'], [1, 2, 3],
    'Chưa yêu, chưa uống cà phê, còn mê thả diều: người lính vừa qua tuổi thiếu niên.')
sort(T, 'Xếp các chi tiết vào đúng nét đẹp của người lính.', ['Giản dị', 'Hiền lành', 'Hoà vào thiên nhiên đất nước'],
     ['Ba lô con cóc', 'Tấm áo màu xanh', 'Cái cười hiền lành', 'Mắt như suối biếc', 'Vai đầy núi non'], [0, 0, 1, 2, 2],
     'Trang phục giản dị, nụ cười hiền, hình ảnh người lính hoá thân vào suối, núi.')
mcq(T, 'Cụm từ "những năm máu lửa" gợi điều gì?', ['Những năm chiến tranh ác liệt, nhiều mất mát', 'Mùa hè nắng nóng', 'Những ngày lễ hội', 'Thời gian người lính đi học'],
    '"Máu lửa" chỉ bom đạn, hi sinh: thời kì chiến tranh.')
mcq(T, 'Hình ảnh "Anh thành ngọn lửa / Bạn bè mang theo" thể hiện điều gì?', ['Người lính hi sinh nhưng vẫn sống trong lòng đồng đội', 'Người lính bị thương nhẹ', 'Đồng đội bỏ quên người lính', 'Người lính trở về quê'],
    'Ngọn lửa là sự hi sinh và tinh thần của anh; đồng đội mang theo như ghi nhớ, tiếp bước.')
mcq(T, 'Hai câu "Anh ngồi lặng lẽ / Dưới cội mai vàng" gợi hình ảnh gì?', ['Người lính như vẫn ở lại cùng núi rừng, mùa xuân đất nước', 'Người lính đang nghỉ phép ở nhà', 'Người lính đi chợ Tết', 'Người lính trồng cây mai'],
    'Trong tưởng tượng của tác giả, người lính đã hi sinh vẫn hiện diện giữa thiên nhiên, mùa xuân.')
mcq(T, 'Nhịp 2/2 kết hợp giọng kể đều đều trong bài có tác dụng gì?', ['Gợi giọng đồng dao, câu chuyện dễ nhớ, lắng sâu', 'Làm bài thơ ồn ào, sôi động', 'Khiến bài thơ khó đọc', 'Không có tác dụng gì'],
    'Nhịp 2/2 như lời đồng dao, kể chuyện người lính nhẹ nhàng mà xúc động.')
mcq(T, 'Nhan đề "Đồng dao mùa xuân" gợi ý nghĩa gì?', ['Khúc hát giản dị về người lính đã làm nên mùa xuân đất nước', 'Bài đồng dao trẻ em hát trong trò chơi mùa xuân', 'Bài hát chúc Tết', 'Mùa xuân không có chiến tranh'],
    'Giọng đồng dao kể về người lính trẻ; mùa xuân là tuổi xuân của anh và mùa xuân hoà bình anh góp phần làm nên.')

# ---------------- Gặp lá cơm nếp
T_('v2b', 'Gặp lá cơm nếp (Thanh Thảo)', 'D2', 'vb', VB,
   'Bài thơ năm chữ. Người lính hành quân xa nhà, gặp lá cơm nếp trong rừng Trường Sơn, nhớ bát xôi mùa gặt, nhớ mẹ, nhớ quê hương. Tình mẹ hoà vào tình yêu đất nước.',
   [('Tác giả', 'Thanh Thảo sinh năm 1946, quê Quảng Ngãi; nhà thơ, nhà báo, viết nhiều về chiến tranh và thời hậu chiến. Tác phẩm: Những người đi tới biển, Dấu chân qua trảng cỏ…'),
    ('Thể thơ', 'Thơ năm chữ; 3 khổ 4 dòng và 1 khổ 2 dòng; vần chân, nhịp linh hoạt.'),
    ('Nội dung', 'Khổ 1: gặp lá cơm nếp, thèm bát xôi mùa gặt. Khổ 2: nhớ mẹ nhặt lá, đun bếp, thổi cơm nếp. Khổ 3: nhớ mẹ và đất nước, "chia đều nỗi nhớ thương". Khổ 4: cây nhỏ rừng Trường Sơn hiểu lòng người lính.'),
    ('Ý nghĩa', 'Tình yêu mẹ gắn với tình yêu quê hương, đất nước của người lính.')])
T = 'v2b'
mcq(T, 'Bài "Gặp lá cơm nếp" thuộc thể thơ nào?', ['Năm chữ', 'Bốn chữ', 'Lục bát', 'Song thất lục bát'],
    'Mỗi dòng năm tiếng, ví dụ: "Xa nhà đã mấy năm".')
mcq(T, 'Hoàn cảnh nào khiến người con nhớ về mẹ?', ['Người lính xa nhà, bắt gặp lá cơm nếp trên đường hành quân', 'Người con đang ở nhà ăn cỗ', 'Người con đi học xa', 'Người con đi chợ mua xôi'],
    'Xa nhà đã mấy năm, gặp lá cơm nếp có mùi thơm như xôi, người lính nhớ mẹ, nhớ quê.')
tap(T, 'Chạm vào các hoạt động của mẹ trong kí ức người con.', 'Mẹ ở đâu, chiều nay / Nhặt lá về đun bếp / Phải mẹ thổi cơm nếp',
    ['Mẹ ở đâu', 'chiều nay', 'Nhặt lá', 'đun bếp', 'thổi cơm nếp'], [2, 3, 4],
    'Nhặt lá, đun bếp, thổi cơm nếp: hình ảnh mẹ tần tảo, chăm lo cho con.')
mcq(T, 'Cụm từ "thơm suốt đường con" gợi điều gì?', ['Tình mẹ theo con trên mọi chặng đường', 'Mùi xôi bay rất xa', 'Con đường trải đầy hoa', 'Con đi đâu cũng mang theo xôi'],
    'Hương xôi của mẹ thành hương vị yêu thương, đi cùng người con suốt đường hành quân.')
mcq(T, 'Hình ảnh "Mẹ già và đất nước / Chia đều nỗi nhớ thương" thể hiện điều gì?', ['Tình yêu mẹ hoà quyện với tình yêu đất nước', 'Người con nhớ mẹ nhiều hơn đất nước', 'Người con đã quên mẹ', 'Đất nước chia làm hai miền'],
    'Nỗi nhớ được "chia đều": mẹ và đất nước đều thiêng liêng như nhau trong lòng người lính.')
mcq(T, 'Câu "Cây nhỏ rừng Trường Sơn / Hiểu lòng nên thơm mãi" dùng biện pháp gì?', ['Nhân hoá', 'So sánh', 'Nói giảm nói tránh', 'Hoán dụ'],
    'Cây "hiểu lòng" như người: nhân hoá, cây cỏ như cũng thấu nỗi nhớ của người lính.')
mcq(T, 'Khổ thơ cuối khác các khổ trên ở điểm nào?', ['Chỉ có 2 dòng, kết thúc bằng dấu ba chấm', 'Có 6 dòng', 'Viết theo thể lục bát', 'Không có vần'],
    'Khổ cuối ngắn, dấu ba chấm để lại dư âm, cảm xúc như chưa nói hết.')
pair(T, 'So sánh hình thức hai bài thơ. Nhận xét nào đúng?', ['Đồng dao mùa xuân: mỗi dòng 4 tiếng, nhịp chủ yếu 2/2.', 'Gặp lá cơm nếp: mỗi dòng 5 tiếng, nhịp linh hoạt.'],
     ['Hai bài khác nhau về số tiếng mỗi dòng và cách ngắt nhịp', 'Hai bài giống hệt nhau về hình thức', 'Cả hai bài đều là thơ lục bát', 'Cả hai bài đều không có vần'],
     'Một bài bốn chữ, một bài năm chữ; nhịp và cách chia khổ cũng khác nhau.')
mcq(T, 'Từ "gặp" trong nhan đề có gì đặc biệt?', ['Vốn dùng cho người, nay dùng cho chiếc lá, như gặp lại người thân', 'Chỉ việc tình cờ vấp ngã', 'Là từ láy', 'Không mang ý nghĩa gì'],
    '"Gặp" thường nói về người gặp người. Gặp lá cơm nếp như gặp lại mẹ, gặp lại quê.')
mcq(T, 'Hình ảnh người con trong bài thơ là người như thế nào?', ['Người lính yêu mẹ, yêu quê hương, đất nước', 'Người con vô tâm, quên mẹ', 'Người lính sợ hành quân', 'Người con thích ăn xôi hơn tất cả'],
    'Nỗi nhớ mẹ, nhớ quê hoà với tình yêu đất nước: người lính giàu tình cảm.')

# ---------------- Trở gió
T_('v2c', 'Trở gió (Nguyễn Ngọc Tư)', 'D2', 'vb', VB,
   'Bài văn xuôi giàu cảm xúc về gió chướng ở Nam Bộ. Mỗi mùa gió về, tác giả vừa mừng vừa buồn; gió chướng gắn với Tết, mùa thu hoạch và nỗi nhớ quê nhà.',
   [('Tác giả', 'Nguyễn Ngọc Tư sinh năm 1976, quê Cà Mau. Văn trong sáng, mộc mạc, tâm hồn tinh tế, nhạy cảm, giàu yêu thương. Trích từ "Tạp văn Nguyễn Ngọc Tư".'),
    ('Gió chướng', 'Gió mùa thổi mạnh ở Nam Bộ vào những tháng cuối năm âm lịch, từ hướng đông bắc.'),
    ('Tâm trạng "tôi"', 'Lộn xộn, ngổn ngang: mừng đó rồi bực đó; buồn vì sắp hết năm, già thêm một tuổi; nhưng vẫn mong gió vì gió chướng là gió Tết.'),
    ('Ý nghĩa', 'Gió chướng gợi tuổi thơ, mùa màng, người má và nỗi nhớ quê da diết; câu hỏi cuối bài thể hiện tình yêu quê hương.')])
T = 'v2c'
mcq(T, '"Gió chướng" trong bài là loại gió nào?', ['Gió mùa thổi mạnh ở Nam Bộ vào cuối năm âm lịch', 'Gió nóng mùa hè ở miền Trung', 'Gió biển thổi vào ban đêm', 'Gió lốc trong cơn bão'],
    'Theo chú thích SGK: gió mùa thổi mạnh ở Nam Bộ vào những tháng cuối năm âm lịch, hướng đông bắc.')
mcq(T, 'Tác giả đón gió chướng với tâm trạng như thế nào?', ['Lộn xộn, ngổn ngang: vừa mừng vừa bực, vừa buồn', 'Hoàn toàn vui vẻ', 'Sợ hãi, muốn trốn', 'Thờ ơ, không để ý'],
    'Tác giả viết mình đón gió "với một tâm trạng lộn xộn, ngổn ngang. Mừng đó rồi bực đó."')
mcq(T, 'Vì sao "tôi" thấy buồn mỗi khi gió chướng về?', ['Vì gió báo sắp hết năm, mình sắp già thêm một tuổi', 'Vì gió làm đổ nhà', 'Vì không được đi học', 'Vì gió mang mưa bão'],
    'Gió về là sắp hết năm, sắp già thêm một tuổi mà "mình đã kịp sống gì đâu".')
mcq(T, 'Vì sao "tôi" vẫn mong gió chướng về?', ['Gió chướng là gió Tết, gắn với niềm vui tuổi thơ và mùa thu hoạch', 'Vì gió làm mát nhà', 'Vì muốn thả diều', 'Vì gió đuổi muỗi'],
    'Hồi nhỏ, gió về là sắp được quần áo, dép mới; mùa gió chướng cũng là mùa thu hoạch.')
tap(T, 'Chạm vào các hình ảnh cho thấy "mùa gió chướng cũng là mùa thu hoạch".', 'Lúa vừa chín tới, mùi rơm thơm ngang đồng, liếp mía già nước ngọt, vú sữa chín căng bóng.',
    ['Lúa vừa chín tới', 'mùi rơm thơm ngang đồng', 'liếp mía già nước ngọt', 'vú sữa chín căng bóng'], [0, 1, 2, 3],
    'Lúa, mía, vú sữa đều chín khi gió chướng về: mùa thu hoạch, hi vọng.')
mcq(T, 'Tâm trạng của má khi nghe gió chướng khác "tôi" ở điểm nào?', ['Má lo nghèo, sợ không lo nổi cái Tết tử tế cho cả nhà', 'Má rất vui vì sắp đi chơi', 'Má không nghe thấy gió', 'Má giận "tôi"'],
    'Gió làm má xốn xang vì nỗi nghèo, lo cái Tết cho cả nhà.')
mcq(T, 'Câu "Ôi! Gió chướng." ở đầu bài là kiểu câu gì, thể hiện điều gì?', ['Câu cảm thán, bộc lộ cảm xúc khi gió về', 'Câu hỏi, hỏi gió từ đâu tới', 'Câu cầu khiến, yêu cầu gió dừng', 'Câu kể, thông báo thời tiết'],
    'Từ "Ôi!" và dấu chấm than: câu bộc lộ cảm xúc dạt dào.')
mcq(T, 'Câu hỏi cuối bài "liệu ở đó, có ai bán một mùa gió cho tôi?" thể hiện điều gì?', ['Nỗi nhớ quê da diết; quê hương là thứ không mua được', 'Tác giả muốn đi siêu thị', 'Tác giả muốn bán gió', 'Tác giả ghét gió chướng'],
    'Ở nơi xa có đủ thứ hàng Tết nhưng không ai bán được mùa gió quê nhà.')
mcq(T, 'Cách viết "Cồn cào. Nồng nhiệt. Mà thiệt dịu dàng." có tác dụng gì?', ['Câu ngắn, ngắt quãng, nhấn mạnh cảm xúc dồn dập về gió', 'Giúp câu văn dài hơn', 'Kể lại sự việc theo thứ tự', 'Giải thích cách gió thổi'],
    'Những câu rất ngắn liên tiếp tạo nhịp dồn dập, như cảm xúc trào dâng khi gió về.')
mcq(T, 'Từ "thiệt", "tánh", "má" trong bài cho thấy điều gì?', ['Lời văn mang đậm giọng Nam Bộ', 'Tác giả viết sai chính tả', 'Đây là từ Hán Việt', 'Đây là thuật ngữ khoa học'],
    'Đây là từ ngữ địa phương Nam Bộ (thiệt = thật, tánh = tính, má = mẹ), tạo giọng văn mộc mạc.')
