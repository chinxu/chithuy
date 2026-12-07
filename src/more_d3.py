# -*- coding: utf-8 -*-
# ===================================================== ĐẢO 3 · CỘI NGUỒN YÊU THƯƠNG
T_('k3', 'Thay đổi kiểu người kể chuyện', 'D3', 'tri', KT,
   'Trong một truyện, nhà văn có thể dùng nhiều ngôi kể: hai, ba người kể ngôi thứ nhất, hoặc kết hợp ngôi thứ nhất và ngôi thứ ba. Thay đổi người kể chuyện giúp câu chuyện được soi chiếu nhiều chiều.',
   [('Các ngôi kể', 'Ngôi thứ nhất: người kể xưng "tôi", là một nhân vật trong truyện. Ngôi thứ ba: người kể giấu mình, gọi nhân vật bằng tên.'),
    ('Thay đổi kiểu người kể chuyện', 'Có tác phẩm dùng hai, ba người kể chuyện ngôi thứ nhất; có tác phẩm kết hợp người kể ngôi thứ nhất và ngôi thứ ba.'),
    ('Tác dụng', 'Sự thay đổi luôn thể hiện ý đồ nghệ thuật của tác giả. Mỗi ngôi kể mang một cách nhìn nhận, đánh giá riêng, khiến câu chuyện được soi chiếu từ nhiều chiều, phong phú, hấp dẫn, nhiều ý nghĩa.'),
    ('Ví dụ', '"Người thầy đầu tiên": phần (1), (4) do người hoạ sĩ kể; phần (2), (3) do An-tư-nai kể. Cả hai đều xưng "tôi".')])
T = 'k3'
fill(T, 'Điền từ còn thiếu.', 'Trong một truyện kể, nhà văn có thể sử dụng nhiều [...] khác nhau.', ['ngôi kể', 'đề tài', 'thể thơ', 'vần'],
     'SGK: "Trong một truyện kể, nhà văn có thể sử dụng nhiều ngôi kể khác nhau."')
mcq(T, 'Có những cách thay đổi kiểu người kể chuyện nào?', ['Dùng nhiều người kể ngôi thứ nhất, hoặc kết hợp ngôi thứ nhất với ngôi thứ ba', 'Chỉ đổi tên nhân vật', 'Đổi từ thơ sang văn xuôi', 'Thay đổi nhan đề truyện'],
    'Hai cách: hai, ba người kể ngôi thứ nhất; hoặc kết hợp người kể ngôi thứ nhất và ngôi thứ ba.')
mcq(T, 'Nhận định "Có tác phẩm sử dụng hai, ba người kể chuyện ngôi thứ ba" đúng hay sai theo SGK?', ['Sai: SGK nói hai, ba người kể ngôi thứ NHẤT', 'Đúng hoàn toàn', 'Đúng, vì truyện nào cũng vậy', 'Sai, vì truyện chỉ có một ngôi kể'],
    'SGK: "Có tác phẩm sử dụng hai, ba người kể chuyện ngôi thứ nhất". Đây là câu hỏi hay gặp trong tài liệu ôn tập.')
mcq(T, 'Tác dụng của việc thay đổi kiểu người kể chuyện là gì?', ['Câu chuyện được soi chiếu nhiều chiều, phong phú, hấp dẫn, nhiều ý nghĩa', 'Làm câu chuyện ngắn hơn', 'Giúp người đọc khỏi phải suy nghĩ', 'Không có tác dụng'],
    'Mỗi ngôi kể mang một cách nhìn riêng nên câu chuyện thêm nhiều chiều.')
sort(T, 'Xếp mỗi đoạn văn vào đúng ngôi kể.', ['Ngôi thứ nhất', 'Ngôi thứ ba'],
     ['Tôi nhắm mắt, đưa tay sờ từng bông hoa.', 'An-tư-nai rụt rè đứng sau các bạn.', 'Mùa thu năm ngoái tôi nhận được một bức điện.', 'Thầy Đuy-sen bế từng em qua suối.'], [0, 1, 0, 1],
     'Ngôi thứ nhất: người kể xưng "tôi". Ngôi thứ ba: gọi nhân vật bằng tên, người kể giấu mình.')
mcq(T, 'Trong đoạn trích "Người thầy đầu tiên", An-tư-nai là người kể ở những phần nào?', ['Phần (2) và (3)', 'Phần (1) và (4)', 'Cả bốn phần', 'Không phần nào'],
    'Phần (1), (4): người hoạ sĩ kể. Phần (2), (3): An-tư-nai kể. Cả hai đều xưng "tôi".')
fill(T, 'Điền từ còn thiếu.', 'Sự thay đổi kiểu người kể chuyện luôn thể hiện [...] của tác giả.', ['ý đồ nghệ thuật', 'năm sinh', 'quê quán', 'nghề nghiệp'],
     'SGK: sự thay đổi kiểu người kể chuyện luôn thể hiện ý đồ nghệ thuật của tác giả.')
chat(T, 'Bạn Nam muốn kể lại phần (1) truyện "Người thầy đầu tiên" bằng ngôi thứ ba.', 'Câu mở đầu nào đúng yêu cầu?',
     ['Mùa thu năm ấy, người hoạ sĩ nhận được bức điện từ làng gửi đến.', 'Mùa thu năm ngoái tôi nhận được một bức điện.', 'Tôi rất yêu thầy Đuy-sen.', 'Chúng tôi đến trường mới.'],
     'Ngôi thứ ba: gọi nhân vật là "người hoạ sĩ", người kể không xưng "tôi".')
mcq(T, 'Khi người kể xưng "tôi" và là một nhân vật trong truyện, đó là ngôi kể nào?', ['Ngôi thứ nhất', 'Ngôi thứ hai', 'Ngôi thứ ba', 'Không xác định'],
    'Người kể xưng "tôi" là ngôi thứ nhất.')
mcq(T, 'Ưu thế của người kể chuyện ngôi thứ nhất là gì?', ['Kể chân thực, bộc lộ trực tiếp cảm xúc, suy nghĩ của người trong cuộc', 'Biết hết mọi chuyện của tất cả nhân vật', 'Không bao giờ bộc lộ cảm xúc', 'Luôn kể chuyện vui'],
    'Người kể "tôi" kể điều mình chứng kiến, trải qua nên chân thực, giàu cảm xúc.')

# ---------------- Vừa nhắm mắt vừa mở cửa sổ
T_('v3a', 'Vừa nhắm mắt vừa mở cửa sổ (Nguyễn Ngọc Thuần)', 'D3', 'vb', VB,
   'Người bố dạy cậu con trai "nhìn" khu vườn bằng nhiều giác quan: sờ, nghe, ngửi. Nhờ đó cậu bé cứu được bạn Tí và hiểu ra những "món quà" quý giá quanh mình.',
   [('Tác giả', 'Nguyễn Ngọc Thuần sinh năm 1972, quê Bình Thuận, chuyên viết cho thiếu nhi. Tác phẩm đem đến thế giới trong trẻo, đầy chất thơ.'),
    ('Ngôi kể', 'Ngôi thứ nhất, người kể là cậu bé "tôi". Người bố được miêu tả qua lời kể của con.'),
    ('Sự việc chính', 'Bố dạy con nhắm mắt sờ hoa rồi đoán tên → con đoán được cả vườn hoa → con nghe tiếng kêu, chỉ đúng chỗ Tí bị ngã xuống nước → Tí đem ổi biếu bố → bố cho con ngửi hoa rồi gọi tên.'),
    ('Thông điệp', 'Hãy cảm nhận thế giới bằng mọi giác quan, trân trọng những món quà: thiên nhiên, tình thân, tình bạn.')])
T = 'v3a'
mcq(T, 'Truyện được kể theo ngôi thứ mấy?', ['Ngôi thứ nhất, người kể là cậu bé "tôi"', 'Ngôi thứ ba', 'Ngôi thứ nhất, người kể là người bố', 'Ngôi thứ nhất, người kể là Tí'],
    'Cậu bé xưng "tôi" kể về bố, về khu vườn và bạn Tí.')
mcq(T, 'Bố dạy "tôi" cách "nhìn" đặc biệt nào để nhận ra các loài hoa?', ['Nhắm mắt, dùng tay sờ, mũi ngửi để đoán', 'Dùng kính lúp', 'Đọc sách về các loài hoa', 'Đếm số cánh hoa'],
    'Bố cho con nhắm mắt sờ hoa rồi đoán; sau đó chỉ ngửi rồi gọi tên.')
mcq(T, 'Vì sao "tôi" biết chính xác tiếng kêu cứu của Tí vang lên từ đâu?', ['Nhờ luyện tập nghe âm thanh và đoán khoảng cách cùng bố', 'Nhờ có người chỉ đường', 'Vì nhìn thấy Tí ngã', 'Vì Tí hay chơi ở đó'],
    'Cậu bé đã luyện nghe tiếng động và đoán khoảng cách (đoán bố đứng cách bao xa), nên nói ngay được vị trí.')
mcq(T, 'Nhân vật người bố chủ yếu được miêu tả qua lời kể của ai?', ['Cậu con trai "tôi"', 'Thằng Tí', 'Bà Sáu', 'Người kể giấu mình'],
    'Qua lời kể của con, người bố hiện lên gần gũi, giàu tình thương.')
sort(T, 'Xếp chi tiết vào đúng nhân vật.', ['Người bố', 'Cậu bé "tôi"'],
     ['Làm cho con một bình tưới nhỏ', 'Quăng chén cơm chạy ra cứu Tí', 'Nhắm mắt vẫn biết chỗ cây hoàng lan', 'Thấy tên Tí đẹp như một bài hát', 'Ăn ổi Tí biếu dù ít khi ăn ổi', 'Ngửi hoa rồi gọi đúng tên'],
     [0, 0, 1, 1, 0, 1], 'Bố: yêu con, nhân hậu, biết trân trọng. Cậu bé: tinh tế, nhạy cảm, yêu bạn.')
mcq(T, 'Người bố là người như thế nào?', ['Yêu thương con, kiên nhẫn, nhân hậu, tâm hồn phong phú', 'Nghiêm khắc, hay la mắng', 'Thờ ơ với con', 'Chỉ thích làm việc, không chơi với con'],
    'Bố cùng con tưới vườn, đặt thử thách vừa sức, khen con, cứu Tí, trân trọng món quà của Tí.')
mcq(T, 'Cậu bé "tôi" có tính cách gì?', ['Nhạy cảm, tinh tế, yêu bố, yêu bạn, yêu khu vườn', 'Nghịch ngợm, phá vườn hoa', 'Ích kỉ, không chia sẻ bí mật', 'Nhút nhát, sợ bố'],
    'Cậu bé cảm nhận thế giới tinh tế, chia sẻ bí mật với bạn thân, coi khu vườn và bố là món quà.')
mcq(T, 'Theo người bố, điều gì làm một món quà trở nên đẹp?', ['Khi trao và nhận, người ta cũng đẹp lây vì món quà đó', 'Món quà phải đắt tiền', 'Món quà phải được gói đẹp', 'Món quà phải to'],
    'Lời bố: món quà bao giờ cũng đẹp; khi cho hay nhận món quà, ta cũng đẹp lây.')
mcq(T, 'Khi "vừa nhắm mắt vừa mở cửa sổ", cậu bé phát hiện "bí mật" gì?', ['Vẫn "nhìn" thấy khu vườn, bông hoa qua mùi hương, âm thanh', 'Trong vườn có kho báu', 'Bố giấu quà dưới gốc cây', 'Tí lén vào vườn hái hoa'],
    'Nhắm mắt nhưng cậu vẫn cảm nhận được những bông hoa đang nở: thế giới mở ra bằng các giác quan khác.')
mcq(T, 'Nhan đề "Vừa nhắm mắt vừa mở cửa sổ" gợi điều gì?', ['Khi nhắm mắt, các giác quan khác mở ra một thế giới mới', 'Cậu bé ngủ quên bên cửa sổ', 'Một trò chơi trốn tìm', 'Cửa sổ bị hỏng'],
    'Nhắm mắt mà vẫn "mở cửa sổ": thấy thế giới bằng tay, tai, mũi và trái tim.')

# ---------------- Người thầy đầu tiên
T_('v3b', 'Người thầy đầu tiên (Ai-tơ-ma-tốp)', 'D3', 'vb', VB,
   'Thầy Đuy-sen mở lớp học trong nhà kho cũ ở làng quê nghèo, hết lòng dạy chữ, bảo vệ học trò. An-tư-nai mồ côi, được thầy thương yêu và giúp lên tỉnh học. Câu chuyện được kể bởi hai người kể: hoạ sĩ và An-tư-nai.',
   [('Tác giả', 'Trin-ghi-dơ Ai-tơ-ma-tốp (1928 – 2008), nhà văn Cư-rơ-gư-dơ-xtan. Viết về cuộc sống khắc nghiệt mà giàu chất thơ ở quê hương; nhiều cách tân trong nghệ thuật kể chuyện.'),
    ('Tác phẩm', 'Truyện vừa, bối cảnh vùng quê miền núi lạc hậu ở Cư-rơ-gư-dơ-xtan đầu thế kỉ XX.'),
    ('Người kể', 'Phần (1), (4): người hoạ sĩ cùng làng. Phần (2), (3): An-tư-nai. Cả hai xưng "tôi", cùng quê làng Ku-ku-rêu.'),
    ('Nhân vật', 'Thầy Đuy-sen: kiên nhẫn, nhân hậu, hết lòng vì học trò (sửa nhà kho làm lớp, bế học trò qua suối mùa đông). An-tư-nai: mồ côi, sống với chú thím, dạn dĩ, yêu quý và biết ơn thầy.')])
T = 'v3b'
mcq(T, '"Người thầy đầu tiên" thuộc thể loại nào?', ['Truyện vừa', 'Thơ năm chữ', 'Kí', 'Truyện ngụ ngôn'],
    'Chú thích SGK: Người thầy đầu tiên là truyện vừa.')
match(T, 'Nối mỗi phần của đoạn trích với người kể chuyện.', [('Phần (1) và (4)', 'Người hoạ sĩ trẻ cùng làng'), ('Phần (2) và (3)', 'An-tư-nai')],
      'Hai người kể đều ngôi thứ nhất; họ cùng quê và quen biết nhau.')
mcq(T, 'An-tư-nai có hoàn cảnh như thế nào?', ['Mồ côi, sống với chú thím, thiếu thốn tình thương', 'Sống cùng bố mẹ giàu có', 'Là con của thầy Đuy-sen', 'Sống một mình ở thành phố'],
    'Chi tiết: "Chị ấy mồ côi ạ, chị ấy ở với chú thím"; An-tư-nai che chỗ váy thủng.')
tap(T, 'Chạm vào các việc làm cho thấy thầy Đuy-sen hết lòng vì học trò.', 'Thầy một mình sửa nhà kho cũ thành lớp học, bế từng em qua suối mùa đông, xoa đôi chân tím bầm của An-tư-nai cho ấm.',
    ['sửa nhà kho cũ thành lớp học', 'bế từng em qua suối mùa đông', 'xoa đôi chân tím bầm cho ấm'], [0, 1, 2],
    'Mọi việc làm đều thể hiện tấm lòng yêu thương, tận tuỵ của thầy.')
mcq(T, 'Tính cách nổi bật của thầy Đuy-sen là gì?', ['Kiên nhẫn, nhân hậu, có lí tưởng cao đẹp, yêu học trò', 'Nóng nảy, hay trách phạt', 'Lười biếng, bỏ lớp', 'Giàu có, thích khoe khoang'],
    'Thầy dạy chữ trong hoàn cảnh thiếu thốn, đơn độc, vẫn luôn mơ về tương lai tươi sáng cho học trò.')
mcq(T, 'An-tư-nai dành cho thầy Đuy-sen tình cảm gì?', ['Yêu mến, kính trọng, biết ơn, coi thầy như anh ruột', 'Sợ hãi, xa lánh', 'Thờ ơ', 'Ghen tị'],
    'An-tư-nai ước thầy là anh ruột của mình, căm uất khi có người nhạo báng thầy.')
mcq(T, 'Nhờ người thầy đầu tiên, cuộc đời An-tư-nai thay đổi thế nào?', ['Được học chữ, lên tỉnh học, sau này thành viện sĩ', 'Phải bỏ học về làng', 'Trở thành hoạ sĩ', 'Ở lại làm ruộng với chú thím'],
    'Theo tóm tắt SGK: thầy giúp An-tư-nai lên thành phố học; mấy chục năm sau bà là một viện sĩ.')
mcq(T, 'Phó từ "hãy" lặp lại nhiều lần ở phần (4) ("Hãy nhìn đi, hãy nghiên cứu, chọn lọc. Hãy vẽ…") có tác dụng gì?', ['Thể hiện mong muốn, quyết tâm mãnh liệt của người hoạ sĩ', 'Kể lại sự việc theo thứ tự thời gian', 'Miêu tả cảnh thiên nhiên', 'Thể hiện sự do dự'],
    '"Hãy" chỉ sự cầu khiến. Lặp lại nhiều lần như lời tự thúc giục, thể hiện khát khao vẽ bức tranh về thầy.')
mcq(T, 'Người hoạ sĩ có ý tưởng vẽ gì về thầy Đuy-sen?', ['Hai cây phong, cảnh thầy bế trò qua suối, cảnh thầy tiễn An-tư-nai lên tỉnh', 'Chân dung thầy mặc áo vest', 'Ngôi trường mới khánh thành', 'Một trận bão tuyết'],
    'Đó là những hình ảnh in đậm tấm lòng của thầy với học trò.')
mcq(T, 'Việc dùng hai người kể chuyện có tác dụng gì?', ['Câu chuyện về thầy được nhìn từ nhiều phía, chân thực và xúc động hơn', 'Làm câu chuyện rối, khó hiểu', 'Giúp truyện ngắn lại', 'Không có tác dụng'],
    'Hoạ sĩ nhìn từ bên ngoài, An-tư-nai kể từ trải nghiệm của chính mình: câu chuyện soi chiếu nhiều chiều.')

# ---------------- Quê hương (Tế Hanh)
T_('v3c', 'Quê hương (Tế Hanh)', 'D3', 'vb', VB,
   'Bài thơ tám chữ về làng chài ven biển. Cảnh ra khơi khoẻ khoắn, cảnh trở về tấp nập, người dân chài rám nắng, con thuyền như có hồn; xa quê, nhà thơ nhớ "cái mùi nồng mặn".',
   [('Tác giả', 'Tế Hanh (1921 – 2009) quê ở một làng chài ven biển tỉnh Quảng Ngãi. Thơ chân thành, tinh tế; lời giản dị, giàu hình ảnh. Tập thơ: Hoa niên, Lòng miền Nam, Hai nửa yêu thương…'),
    ('Cảnh ra khơi', 'Trời trong, gió nhẹ, sớm mai hồng; thuyền "như con tuấn mã", cánh buồm "như mảnh hồn làng": so sánh, nhân hoá gợi sức sống mạnh mẽ.'),
    ('Cảnh trở về', 'Bến đỗ ồn ào, tấp nập; cá đầy ghe; dân chài da ngăm rám nắng; con thuyền "im bến mỏi trở về nằm" như một cơ thể sống.'),
    ('Tình cảm', 'Nỗi nhớ quê da diết: màu nước xanh, cá bạc, chiếc buồm vôi, mùi nồng mặn của biển.')])
T = 'v3c'
mcq(T, 'Quê hương của Tế Hanh trong bài thơ là nơi nào?', ['Một làng chài ven biển', 'Một bản làng miền núi', 'Một thành phố lớn', 'Một làng trồng lúa ở đồng bằng'],
    'Câu mở đầu: làng tôi làm nghề chài lưới, nước bao vây, cách biển nửa ngày sông.')
tap(T, 'Chạm vào các chi tiết giúp em nhận ra đây là làng chài ven biển.', 'Làng làm nghề chài lưới, trai tráng bơi thuyền đi đánh cá, cá đầy ghe, dân chài da ngăm rám nắng.',
    ['nghề chài lưới', 'bơi thuyền đi đánh cá', 'cá đầy ghe', 'da ngăm rám nắng'], [0, 1, 2, 3],
    'Nghề nghiệp, công việc, thành quả, ngoại hình người dân đều gắn với biển.')
mcq(T, 'Câu thơ so sánh chiếc thuyền "như con tuấn mã" gợi điều gì?', ['Con thuyền lướt đi mạnh mẽ, hăng hái', 'Con thuyền nhỏ bé, yếu ớt', 'Con thuyền đứng yên', 'Con thuyền cũ kĩ'],
    'Tuấn mã là ngựa khoẻ, đẹp. So sánh gợi khí thế băng tới dũng mãnh của con thuyền.')
mcq(T, 'Hình ảnh cánh buồm "như mảnh hồn làng" có ý nghĩa gì?', ['Cánh buồm là biểu tượng cho linh hồn, sức sống của làng chài', 'Cánh buồm bị rách', 'Cánh buồm có màu xanh', 'Cánh buồm rất nặng'],
    'So sánh vật cụ thể (cánh buồm) với cái trừu tượng (hồn làng): cánh buồm mang hồn của cả làng.')
mcq(T, 'Câu "Chiếc thuyền im bến mỏi trở về nằm" dùng biện pháp gì?', ['Nhân hoá', 'So sánh', 'Nói quá', 'Nói giảm nói tránh'],
    'Thuyền "mỏi", "trở về nằm" như người lao động nghỉ ngơi: nhân hoá.')
sort(T, 'Xếp hình ảnh vào đúng cảnh.', ['Cảnh ra khơi', 'Cảnh trở về'],
     ['Trời trong, gió nhẹ, sớm mai hồng', 'Phăng mái chèo vượt trường giang', 'Ồn ào trên bến đỗ', 'Những con cá tươi ngon thân bạc trắng'], [0, 0, 1, 1],
     'Ra khơi: thiên nhiên đẹp, thuyền lướt mạnh. Trở về: bến đông vui, cá đầy ghe.')
mcq(T, 'Hình ảnh người dân chài "Cả thân hình nồng thở vị xa xăm" gợi điều gì?', ['Con người thấm đẫm hơi thở, vị mặn của biển khơi', 'Người dân chài bị ốm', 'Người dân chài sống ở rất xa', 'Người dân chài thích đi du lịch'],
    'Vị xa xăm là vị của biển: con người làng chài mang vẻ đẹp, sức sống của biển cả.')
mcq(T, 'Khổ thơ cuối thể hiện tình cảm gì của nhà thơ?', ['Nỗi nhớ quê hương da diết, gắn bó với làng chài', 'Sự chán ghét làng chài', 'Niềm vui được rời quê', 'Sự sợ hãi biển cả'],
    'Xa cách, nhà thơ luôn tưởng nhớ nước xanh, cá bạc, buồm vôi và "cái mùi nồng mặn".')
mcq(T, 'Câu "Tôi thấy nhớ cái mùi nồng mặn quá!" có gì đặc biệt?', ['Nhớ quê qua mùi vị, một cảm nhận rất riêng, chân thành', 'Nhà thơ không thích mùi biển', 'Câu thơ kể về món ăn', 'Câu thơ tả màu sắc'],
    'Mùi nồng mặn là mùi biển, mùi cá, mùi mồ hôi: hương vị quê hương thấm vào kí ức.')
mcq(T, 'Bài thơ cho thấy vẻ đẹp nào của con người làng chài?', ['Khoẻ khoắn, cần cù, gắn bó với biển', 'Yếu ớt, sợ sóng gió', 'Lười lao động', 'Chỉ thích buôn bán'],
    'Trai tráng ra khơi, dân làng tấp nập đón ghe, da ngăm rám nắng: vẻ đẹp lao động khoẻ khoắn.')

# ---------------- Tiếng Việt: Số từ
T_('st', 'Số từ', 'D3', 'tv', 'Câu & từ loại',
   'Số từ là những từ chỉ số lượng hoặc thứ tự của sự vật. Cần phân biệt số từ với danh từ chỉ đơn vị như đôi, chục, tá.',
   [('Số từ là gì?', 'Số từ là những từ chỉ số lượng hoặc thứ tự của sự vật.'),
    ('Số từ chỉ số lượng', 'Gồm số lượng xác định (một, hai, ba chục…) và số lượng ước chừng (vài, dăm, mươi, dăm ba, ba bốn…). Thường đứng trước danh từ.'),
    ('Số từ chỉ thứ tự', 'Thường kết hợp với thứ, hạng, loại, số; đứng sau danh từ trung tâm. Ví dụ: bàn thứ nhất.'),
    ('Lưu ý', 'Đôi, chục, tá… là danh từ chỉ đơn vị: kết hợp được với số từ ở trước và từ ấy, này ở sau (ba đôi ấy, hai chục này). Số từ thì không. Có số từ vốn chỉ số lượng xác định nhưng mang nghĩa biểu trưng là nhiều: "chín nghề" trong "Một nghề cho chín còn hơn chín nghề".')])
T = 'st'
fill(T, 'Điền từ còn thiếu.', 'Số từ là những từ chỉ [...] của sự vật.', ['số lượng hoặc thứ tự', 'hình dáng hoặc màu sắc', 'hoạt động hoặc trạng thái', 'tên riêng'],
     'Định nghĩa trong SGK: số từ chỉ số lượng hoặc thứ tự của sự vật.')
tap(T, 'Chạm vào số từ trong câu.', 'Buổi chiều ra đồng về, bố thường dẫn tôi ra vườn, hai bố con thi nhau tưới.',
    ['Buổi chiều', 'bố', 'tôi', 'hai', 'thi nhau'], [3], '"Hai" chỉ số lượng người (hai bố con).')
tap(T, 'Chạm vào số từ chỉ số lượng ƯỚC CHỪNG.', 'Chúng tôi gặp nhau và nói dăm ba câu chuyện.',
    ['Chúng tôi', 'gặp nhau', 'dăm ba', 'câu chuyện'], [2], '"Dăm ba" chỉ số lượng không chính xác, ước chừng.')
sort(T, 'Xếp số từ in trong ngoặc vào đúng nhóm.', ['Chỉ số lượng', 'Chỉ thứ tự'],
     ['(hai) loại hoa', 'bàn (thứ nhất)', '(vài) người bạn', 'giải (hạng ba)', '(mười) quyển vở', 'tầng (thứ năm)'], [0, 1, 0, 1, 0, 1],
     'Số từ chỉ số lượng đứng trước danh từ; số từ chỉ thứ tự đi với "thứ, hạng…" và đứng sau danh từ.')
mcq(T, 'Từ "đôi" trong "ba đôi tất ấy" là từ loại gì?', ['Danh từ chỉ đơn vị', 'Số từ', 'Phó từ', 'Tính từ'],
    '"Đôi" kết hợp được với số từ (ba) phía trước và "ấy" phía sau, nên là danh từ chỉ đơn vị.')
mcq(T, 'Trong câu "Nó là thằng Tí, con bà Sáu.", từ "Sáu" có phải số từ không?', ['Không, "Sáu" là tên riêng nên được viết hoa', 'Có, chỉ số lượng là sáu', 'Có, chỉ thứ tự', 'Là phó từ'],
    '"Sáu" ở đây dùng để gọi tên người (có thể là thứ tự trong nhà), là danh từ riêng, không chỉ số lượng.')
mcq(T, 'Trong câu tục ngữ "Một nghề cho chín còn hơn chín nghề", "chín" thứ hai mang nghĩa gì?', ['Nghĩa biểu trưng là nhiều', 'Đúng chín nghề, không hơn không kém', 'Chỉ thứ tự thứ chín', 'Chỉ sự chín của quả'],
    'Số từ vốn chỉ số lượng xác định nhưng ở đây mang nghĩa biểu trưng: nhiều nghề.')
mcq(T, 'Câu nào chứa số từ chỉ thứ tự?', ['Tôi ngồi bàn thứ nhất.', 'Tôi có hai cây bút.', 'Lớp có vài bạn vắng.', 'Mẹ mua một chục trứng.'],
    '"Thứ nhất" đứng sau danh từ "bàn", chỉ thứ tự.')
chat(T, 'Bạn Hoa nói: "Trong cụm hai chục trứng, cả hai và chục đều là số từ."', 'Em trả lời Hoa thế nào?',
     ['"Hai" là số từ, còn "chục" là danh từ chỉ đơn vị', 'Đúng, cả hai đều là số từ', '"Chục" là số từ, "hai" là danh từ', 'Cả hai đều là phó từ'],
     '"Chục" kết hợp được với "này" phía sau (hai chục này) nên là danh từ chỉ đơn vị.')
mcq(T, 'Từ "vài" trong "vài quyển sách" thuộc loại số từ nào?', ['Số từ chỉ số lượng ước chừng', 'Số từ chỉ thứ tự', 'Số từ chỉ số lượng xác định', 'Không phải số từ'],
    '"Vài" không cho biết con số chính xác: số lượng ước chừng.')
match(T, 'Nối thành ngữ với nghĩa biểu trưng của số từ.', [('Ba chìm bảy nổi', 'Nhiều lần long đong, vất vả'), ('Năm lần bảy lượt', 'Rất nhiều lần'), ('Một lòng một dạ', 'Trung thành, không thay đổi')],
      'Số từ trong thành ngữ thường không chỉ số đếm thật mà mang nghĩa biểu trưng.')

# ---------------- Tiếng Việt: Phó từ
T_('pt', 'Phó từ', 'D3', 'tv', 'Câu & từ loại',
   'Phó từ là những từ chuyên đi kèm danh từ, động từ, tính từ để bổ sung ý nghĩa. Phó từ đi kèm danh từ chỉ số lượng (những, các, mọi, mỗi, từng). Phó từ đi kèm động từ, tính từ chỉ thời gian, phủ định, mức độ, cầu khiến…',
   [('Phó từ là gì?', 'Là những từ chuyên đi kèm để bổ sung ý nghĩa cho danh từ, động từ, tính từ.'),
    ('Phó từ đi kèm danh từ', 'Làm thành tố phụ trước cho danh từ, bổ sung ý nghĩa về số lượng: những, các, mọi, mỗi, từng… Ví dụ: Những bức tranh ấy đẹp lắm.'),
    ('Phó từ đi kèm động từ, tính từ', 'Đứng trước hoặc sau động từ, tính từ, bổ sung ý nghĩa: thời gian (đã, đang, sẽ), tiếp diễn tương tự (cũng, vẫn), phủ định (không, chưa), cầu khiến (hãy, đừng), mức độ (rất, lắm, quá), kết quả (được, mất)…'),
    ('Ví dụ', '"Hãy nhìn tôi đây!" – "hãy" chỉ cầu khiến. "Em thông minh lắm." – "lắm" chỉ mức độ.')])
T = 'pt'
fill(T, 'Điền từ còn thiếu.', 'Phó từ là những từ chuyên đi kèm để bổ sung ý nghĩa cho danh từ, [...].', ['động từ, tính từ', 'số từ, đại từ', 'quan hệ từ', 'thán từ'],
     'SGK: phó từ đi kèm danh từ, động từ, tính từ.')
tap(T, 'Chạm vào phó từ đi kèm DANH TỪ.', 'Những lúc ấy, thầy Đuy-sen đã bế các em qua suối.',
    ['Những', 'lúc ấy', 'thầy Đuy-sen', 'đã', 'bế', 'các', 'em'], [0, 5],
    '"Những" (trước "lúc"), "các" (trước "em") bổ sung ý nghĩa số lượng cho danh từ. "Đã" đi kèm động từ.')
tap(T, 'Chạm vào phó từ đi kèm ĐỘNG TỪ, TÍNH TỪ.', 'An-tư-nai, cái tên hay quá, mà em thì chắc là ngoan lắm phải không?',
    ['cái tên', 'hay', 'quá', 'em', 'ngoan', 'lắm'], [2, 5], '"Quá" bổ sung cho "hay", "lắm" bổ sung cho "ngoan": chỉ mức độ.')
match(T, 'Nối phó từ với ý nghĩa nó bổ sung.', [('đã, đang, sẽ', 'Quan hệ thời gian'), ('không, chưa', 'Phủ định'), ('hãy, đừng', 'Cầu khiến'), ('rất, lắm, quá', 'Mức độ')],
      'Phó từ đi kèm động từ, tính từ bổ sung nhiều loại ý nghĩa khác nhau.')
mcq(T, 'Phó từ "cũng" trong câu "Chúng tôi cũng đứng dậy cõng những bao ki-giắc lên lưng." bổ sung ý nghĩa gì?', ['Sự tiếp diễn tương tự', 'Phủ định', 'Mức độ', 'Cầu khiến'],
    '"Cũng" cho biết hành động diễn ra tương tự như người khác.')
mcq(T, 'Trong câu "Hãy nhìn tôi đây!", phó từ "hãy" có tác dụng gì?', ['Chỉ sự cầu khiến, mệnh lệnh', 'Chỉ thời gian', 'Chỉ mức độ', 'Chỉ số lượng'],
    '"Hãy" đứng trước động từ "nhìn", chỉ sự cầu khiến.')
sort(T, 'Xếp phó từ vào đúng nhóm.', ['Đi kèm danh từ', 'Đi kèm động từ, tính từ'],
     ['mọi', 'đã', 'từng', 'rất', 'mỗi', 'không'], [0, 1, 0, 1, 0, 1],
     'Mọi, từng, mỗi đi kèm danh từ (chỉ số lượng). Đã, rất, không đi kèm động từ, tính từ.')
fill(T, 'Chọn phó từ chỉ PHỦ ĐỊNH điền vào chỗ trống.', 'Tôi [...] nghĩ ra được cách gì hơn là kể hết chuyện này.', ['không', 'rất', 'đã', 'hãy'],
     '"Không" là phó từ phủ định, đứng trước động từ "nghĩ".')
mcq(T, 'Câu nào có phó từ chỉ quan hệ thời gian?', ['Bố đang tưới hoa ngoài vườn.', 'Em thông minh lắm.', 'Mọi người đều vui.', 'Đừng chạy ngoài hành lang!'],
    '"Đang" chỉ hành động diễn ra ở hiện tại: quan hệ thời gian.')
chat(T, 'Bạn Tú viết: "Thầy Đuy-sen thương học trò." Cô yêu cầu thêm một phó từ chỉ MỨC ĐỘ.', 'Câu nào đúng yêu cầu?',
     ['Thầy Đuy-sen rất thương học trò.', 'Thầy Đuy-sen đã thương học trò.', 'Thầy Đuy-sen không thương học trò.', 'Các thầy thương học trò.'],
     '"Rất" là phó từ chỉ mức độ. "Đã" chỉ thời gian, "không" chỉ phủ định, "các" đi kèm danh từ.')
mcq(T, 'Từ "những" trong "Những bức tranh ấy đẹp lắm." bổ sung ý nghĩa gì?', ['Số lượng (nhiều) cho danh từ "bức tranh"', 'Thời gian cho động từ', 'Mức độ cho tính từ', 'Phủ định'],
    'Phó từ "những" đứng trước danh từ, chỉ số lượng.')
