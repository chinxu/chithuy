# -*- coding: utf-8 -*-
# Bổ sung: Tri thức Ngữ văn + Đọc hiểu văn bản (Bài 1–4), Tiếng Việt Bài 3–4, Luyện đề.
# Nguồn: SGK Ngữ văn 7 tập một (KNTT) và tài liệu dạy học của giáo viên. Trích dẫn ngắn, còn lại diễn đạt lại.
# File này được exec trong content.py (dùng chung TOPICS, mcq, tap, sort, match, fill, pair, chat, order).

KT, VB = 'Tri thức Ngữ văn', 'Đọc hiểu văn bản'
for t in TOPICS.values(): t.setdefault('zone', 'tv')

def T_(key, name, isl, zone, area, keytxt, theory, **kw):
    TOPICS[key] = dict(name=name, isl=isl, zone=zone, area=area, key=keytxt, theory=theory, **kw)

# ===================================================== ĐẢO 1 · BẦU TRỜI TUỔI THƠ
T_('k1', 'Đề tài, chi tiết, tính cách nhân vật', 'D1', 'tri', KT,
   'Đề tài là phạm vi đời sống được thể hiện trong tác phẩm. Chi tiết là yếu tố nhỏ nhất tạo nên thế giới hình tượng. Tính cách nhân vật bộc lộ qua hành động, cách ứng xử, cảm xúc, suy nghĩ.',
   [('Đề tài', 'Đề tài là phạm vi đời sống được thể hiện trong tác phẩm văn học. Có thể xác định đề tài dựa vào loại sự kiện được miêu tả (chiến tranh, trinh thám, phiêu lưu…), không gian được tái hiện (miền núi, nông thôn, thành thị…) hoặc loại nhân vật ở vị trí trung tâm (trẻ em, người nông dân, người lính…). Một tác phẩm có thể có nhiều đề tài, trong đó có một đề tài chính.'),
    ('Chi tiết', 'Chi tiết là yếu tố nhỏ nhất tạo nên thế giới hình tượng (thiên nhiên, con người, sự kiện…), có tầm quan trọng đặc biệt trong việc làm tác phẩm sinh động, lôi cuốn.'),
    ('Tính cách nhân vật', 'Là những đặc điểm riêng, tương đối ổn định của nhân vật. Tính cách bộc lộ qua hành động, cách ứng xử, cảm xúc, suy nghĩ; qua các mối quan hệ; qua lời kể và suy nghĩ của nhân vật khác.'),
    ('Văn bản tóm tắt', 'Là dạng rút gọn của văn bản gốc. Dung lượng nhỏ nhưng phải phản ánh trung thành nội dung cơ bản của văn bản gốc, dùng các từ ngữ quan trọng của văn bản gốc.')])
T = 'k1'
fill(T, 'Điền từ còn thiếu.', '[...] là phạm vi đời sống được thể hiện trong tác phẩm văn học.', ['Đề tài', 'Chủ đề', 'Chi tiết', 'Cốt truyện'],
     'Đề tài trả lời câu hỏi: tác phẩm viết về mảng đời sống nào (trẻ em, người lính, nông thôn…).')
mcq(T, 'Có thể dựa vào đâu để xác định đề tài của một tác phẩm?', ['Loại sự kiện, không gian được tái hiện, loại nhân vật trung tâm', 'Số trang và số chương của tác phẩm', 'Năm sinh của tác giả', 'Số lượng từ láy trong tác phẩm'],
    'SGK nêu ba căn cứ: loại sự kiện (chiến tranh, phiêu lưu…), không gian (miền núi, nông thôn…), loại nhân vật trung tâm (trẻ em, người lính…).')
match(T, 'Nối mỗi đề tài với căn cứ dùng để gọi tên nó.', [('Đề tài chiến tranh', 'Loại sự kiện được miêu tả'), ('Đề tài miền núi', 'Không gian được tái hiện'), ('Đề tài trẻ em', 'Loại nhân vật trung tâm')],
      'Chiến tranh là loại sự kiện, miền núi là không gian, trẻ em là loại nhân vật được đặt ở trung tâm.')
mcq(T, 'Nhận định nào về đề tài là ĐÚNG?', ['Một tác phẩm có thể có nhiều đề tài, trong đó có một đề tài chính', 'Mỗi tác phẩm chỉ có đúng một đề tài', 'Đề tài là bài học tác giả muốn gửi gắm', 'Đề tài chỉ có ở truyện, thơ không có đề tài'],
    'SGK: "Một tác phẩm có thể gồm nhiều đề tài, trong đó có một đề tài chính". Bài học gửi gắm là chủ đề, thông điệp, không phải đề tài.')
fill(T, 'Điền từ còn thiếu.', '[...] là yếu tố nhỏ nhất tạo nên thế giới hình tượng của tác phẩm.', ['Chi tiết', 'Đề tài', 'Nhân vật', 'Ngôi kể'],
     'Chi tiết nhỏ nhưng quan trọng: nó làm cho thiên nhiên, con người, sự kiện trong tác phẩm hiện lên sinh động.')
sort(T, 'Xếp các chi tiết về nhân vật vào đúng nhóm.', ['Hành động', 'Lời nói', 'Suy nghĩ, cảm xúc'],
     ['Anh Hiền đặt chú bồng chanh trở lại tổ', '"Thôi tha cho vợ chồng nó, chúng nó còn có con nhỏ."', 'Hoài thương đôi bồng chanh phải đi xây tổ mới', 'Tía nuôi đi trước phát gai dọn đường', 'Cò hỏi: "Đố mày biết con ong mật là con nào?"', 'An ngại hỏi vì sợ Cò coi thường mình'],
     [0, 1, 2, 0, 1, 2], 'Tính cách nhân vật được bộc lộ qua hành động, lời nói, suy nghĩ, cảm xúc.')
mcq(T, 'Tính cách nhân vật được bộc lộ qua những phương diện nào?', ['Hành động, ứng xử, cảm xúc, suy nghĩ, các mối quan hệ, lời của nhân vật khác', 'Chỉ qua ngoại hình', 'Chỉ qua lời người kể chuyện nhận xét trực tiếp', 'Chỉ qua tên gọi của nhân vật'],
    'Tính cách bộc lộ qua mọi hành động, cách ứng xử, cảm xúc, suy nghĩ; còn qua mối quan hệ và lời kể, suy nghĩ của nhân vật khác.')
mcq(T, 'Yêu cầu nào KHÔNG đúng với một văn bản tóm tắt?', ['Thêm suy nghĩ riêng của người tóm tắt để bài hay hơn', 'Phản ánh đúng nội dung văn bản gốc', 'Nêu được các ý chính, điểm quan trọng', 'Dùng các từ ngữ quan trọng của văn bản gốc'],
    'Văn bản tóm tắt phải trung thành với văn bản gốc, không thêm ý kiến riêng.')
chat(T, 'Bạn Lan tóm tắt truyện "Bồng chanh đỏ" nhưng bỏ mất sự việc anh Hiền thả con chim về tổ.', 'Em góp ý cho Lan thế nào?',
     ['Cần giữ sự việc đó vì đây là bước ngoặt nhận thức của Hoài', 'Bỏ được, vì chi tiết đó không quan trọng', 'Nên thêm cảm nghĩ của Lan thay vào chỗ đó', 'Chỉ cần ghi tên tác giả là đủ'],
     'Văn bản tóm tắt phải giữ các sự việc chính. Việc anh Hiền thả chim là sự việc làm thay đổi suy nghĩ của Hoài.')
tap(T, 'Chạm vào chi tiết miêu tả CẢM XÚC, SUY NGHĨ của nhân vật.', 'Hoài khoác hai cái lồng không trên vai, lòng bâng khuâng, vừa tiếc mấy con chim vừa thấy thả chúng là việc nên làm.',
    ['khoác hai cái lồng không', 'lòng bâng khuâng', 'vừa tiếc mấy con chim', 'thấy thả chúng là việc nên làm'], [1, 2, 3],
    '"Khoác hai cái lồng" là hành động. Bâng khuâng, tiếc, thấy nên làm là cảm xúc và suy nghĩ.')

# ---------------- Bồng chanh đỏ
T_('v1a', 'Bồng chanh đỏ (Đỗ Chu)', 'D1', 'vb', VB,
   'Truyện kể theo ngôi thứ nhất (người kể là Hoài) về hai anh em Hiền và Hoài với loài chim bồng chanh. Từ ý muốn bắt chim, Hoài hiểu ra phải tôn trọng sự sống và tự do của muôn loài.',
   [('Tác giả', 'Đỗ Chu (tên khai sinh Chu Bá Bình), sinh năm 1944 tại Bắc Giang. Thành công ở truyện ngắn và tuỳ bút; trang viết giàu tính trữ tình.'),
    ('Tác phẩm', 'Trích từ tập "Chuyện mùa hạ". Đề tài: tuổi thơ và thiên nhiên (loài chim). Ngôi kể thứ nhất, người kể là cậu bé Hoài.'),
    ('Sự việc chính', '(1) Anh Hiền chỉ cho Hoài thấy chim bồng chanh đỏ, hai anh em mê loài chim này. (2) Một đêm, hai anh em ra đầm bắt được một con bồng chanh. (3) Anh Hiền thả con chim về tổ vì "chúng nó còn có con nhỏ". (4) Hôm sau, anh Hiền giảng giải cho Hoài hiểu. (5) Trước khi đi chiến đấu, anh Hiền cùng Hoài thả hết chim trong lồng. (6) Đôi bồng chanh trở về đầm sinh lứa con mới.'),
    ('Ý nghĩa', 'Truyện ca ngợi tình yêu thiên nhiên, lòng nhân hậu và sự trưởng thành trong nhận thức của trẻ em: yêu loài vật là để chúng được sống tự do.')])
T = 'v1a'
mcq(T, 'Truyện "Bồng chanh đỏ" được kể theo ngôi thứ mấy? Ai là người kể?', ['Ngôi thứ nhất, người kể là Hoài', 'Ngôi thứ nhất, người kể là anh Hiền', 'Ngôi thứ ba, người kể giấu mình', 'Ngôi thứ nhất, người kể là chim bồng chanh'],
    'Người kể xưng "tôi", là cậu bé Hoài, em của anh Hiền.')
mcq(T, 'Đề tài của truyện "Bồng chanh đỏ" là gì?', ['Tuổi thơ và thiên nhiên (loài chim)', 'Chiến tranh', 'Cuộc sống thành thị', 'Người nông dân trên đồng ruộng'],
    'Truyện xoay quanh hai anh em và loài chim bồng chanh: đề tài tuổi thơ, thiên nhiên.')
order(T, 'Sắp xếp các sự việc chính theo đúng trình tự.', '___', ['Anh Hiền chỉ cho Hoài thấy bồng chanh', 'Hai anh em bắt được một con trong đêm', 'Anh Hiền thả nó về tổ', 'Hai anh em thả hết chim trong lồng', 'Đôi bồng chanh trở về sinh lứa con mới'],
      'Đây là trình tự sự việc trong truyện, từ lúc gặp chim đến khi đôi bồng chanh trở về.')
mcq(T, 'Sự việc nào tạo nên "bước ngoặt" trong nhận thức của Hoài?', ['Anh Hiền thả con bồng chanh về tổ và giảng giải cho Hoài', 'Hoài lần đầu nhìn thấy chim bồng chanh', 'Hoài cho tay vào hang mà không bắt được chim', 'Bạn bè kéo nhau ra bờ đầm'],
    'Việc anh Hiền thả chim và câu hỏi "nếu có đứa nào phá rồi nhà mày thì mày tính sao?" làm Hoài nhận ra mình đang làm điều sai.')
tap(T, 'Chạm vào các hình ảnh nhà văn dùng để ví con chim bồng chanh.', 'Giữa bãi sen xanh rì, một con chim nhỏ, không, một bông hoa đỏ rực, một đốm lửa, bỗng bay vụt lên cao.',
    ['bãi sen xanh rì', 'một bông hoa đỏ rực', 'một đốm lửa', 'bay vụt lên cao'], [1, 2],
    'Con chim được ví như bông hoa đỏ rực, đốm lửa: gợi bộ lông rực rỡ, nổi bật giữa màu xanh của sen.')
chat(T, 'Bạn Minh hỏi: "Sao anh Hiền bắt được chim rồi lại thả ra? Phí công quá!"', 'Câu nào giải thích đúng nhất?',
     ['Anh Hiền thương đôi chim còn con nhỏ, không muốn phá tổ ấm của chúng', 'Anh Hiền sợ chim mổ tay', 'Anh Hiền thấy con chim không đẹp', 'Anh Hiền muốn bắt con khác to hơn'],
     'Anh Hiền nói: "Thôi tha cho vợ chồng nó, chúng nó còn có con nhỏ." Đó là lòng nhân hậu, biết tôn trọng sự sống.')
mcq(T, 'Câu hỏi của anh Hiền "nếu có đứa nào phá rồi nhà mày thì mày tính sao?" giúp Hoài hiểu điều gì?', ['Bắt chim là phá tổ ấm của chúng, giống như bị người khác phá nhà mình', 'Cần đánh những ai phá nhà mình', 'Chim bồng chanh rất dữ', 'Nhà của Hoài cần sửa lại'],
    'Anh Hiền đặt Hoài vào vị trí của con chim để Hoài tự nhận ra mình đang "đóng vai thằng ăn cướp".')
sort(T, 'Xếp các chi tiết vào đúng giai đoạn trong suy nghĩ của Hoài.', ['Trước: muốn chiếm hữu chim', 'Sau: biết yêu thương, tôn trọng chim'],
     ['Ước có một đôi bồng chanh để nuôi', 'Tiếc ngẩn tiếc ngơ khi anh thả chim', '"Lẽ ra hôm qua phải bứng lấy chúng"', 'Thương đôi bồng chanh phải xây tổ mới', 'Mong bồng chanh yên tâm trở về đầm', 'Thấy thả chim là việc người con trai đứng đắn phải làm'],
     [0, 0, 0, 1, 1, 1], 'Hoài thay đổi từ muốn bắt, nuôi chim sang thương và tôn trọng sự tự do của chúng.')
mcq(T, 'Anh Hiền là người như thế nào?', ['Mê chim, hiểu biết về loài chim, nhân hậu và biết dạy em', 'Nóng nảy, hay quát mắng em', 'Chỉ thích bắt chim để bán', 'Nhút nhát, không dám lội xuống đầm'],
    'Anh Hiền mê nuôi chim, hiểu biết nhiều loài chim, thả chim vì thương, khéo giảng giải cho em hiểu.')
mcq(T, 'Câu "Tôi thấy mình có đủ tư cách để nhận lấy sự quý mến của các bạn tôi." cho thấy điều gì ở Hoài?', ['Hoài đã trưởng thành, tự hào vì làm được việc đúng', 'Hoài khoe khoang với các bạn', 'Hoài giận anh Hiền', 'Hoài muốn bắt thêm chim'],
    'Sau khi cùng anh thả chim, Hoài thấy mình đã làm điều đúng đắn. Đó là dấu hiệu của sự trưởng thành.')
mcq(T, 'Hình ảnh đôi bồng chanh trở về đầm, sinh lứa con mới ở cuối truyện có ý nghĩa gì?', ['Thiên nhiên được tôn trọng sẽ trở lại gần gũi, bình yên với con người', 'Đôi chim muốn trả thù bọn trẻ', 'Bọn trẻ lại chuẩn bị bắt chim', 'Đầm nước đã bị bỏ hoang'],
    'Cái kết êm đềm: khi con người biết yêu thương, tôn trọng, loài chim yên tâm trở về sống cùng làng quê.')

# ---------------- Đi lấy mật
T_('v1b', 'Đi lấy mật (Đoàn Giỏi)', 'D1', 'vb', VB,
   'Đoạn trích chương 9 tiểu thuyết "Đất rừng phương Nam". An theo tía nuôi và Cò vào rừng U Minh lấy mật ong. Qua cái nhìn của An, rừng U Minh hiện lên đẹp, giàu có; con người phương Nam chất phác, nhân hậu, giỏi nghề.',
   [('Tác giả', 'Đoàn Giỏi (1925 – 1989), quê Tiền Giang, nhà văn của miền đất phương Nam. Tác phẩm tiêu biểu: Đường về gia hương, Cá bống mú, Đất rừng phương Nam.'),
    ('Tác phẩm', '"Đất rừng phương Nam" kể về cậu bé An lạc gia đình vì chiến tranh, được bố mẹ Cò nhận làm con nuôi. "Đi lấy mật" là chương 9. Ngôi kể thứ nhất, người kể là An.'),
    ('Nhân vật', 'Tía nuôi: từng trải, mạnh mẽ, quan tâm con. Cò: thạo rừng, nhanh nhẹn, hơi tinh nghịch. An: ham học hỏi, hay hỏi, quan sát tinh tế. Má nuôi: dạy An cách "gác kèo" lấy mật.'),
    ('Thiên nhiên', 'Rừng U Minh buổi sáng yên tĩnh, mát lạnh; buổi trưa rực nắng, đầy chim chóc, hương hoa tràm. Thiên nhiên vừa hoang sơ vừa giàu có.')])
T = 'v1b'
mcq(T, '"Đi lấy mật" được trích từ tác phẩm nào?', ['Đất rừng phương Nam', 'Chuyện mùa hạ', 'Đường về gia hương', 'Tuổi thơ dữ dội'],
    'Đoạn trích là chương 9 của tiểu thuyết "Đất rừng phương Nam" (Đoàn Giỏi).')
match(T, 'Nối mỗi nhân vật với mối quan hệ của họ với An.', [('Tía nuôi', 'Cha nuôi của An'), ('Má nuôi', 'Người dạy An cách gác kèo'), ('Cò', 'Anh em nuôi, bạn đồng hành của An')],
      'An được bố mẹ Cò cưu mang, nhận làm con nuôi. Cò là con ruột của tía má nuôi.')
mcq(T, 'Người kể chuyện trong đoạn trích là ai?', ['An, xưng "tôi"', 'Cò, xưng "tôi"', 'Tía nuôi', 'Người kể giấu mình, ngôi thứ ba'],
    'Đoạn trích kể theo ngôi thứ nhất; cảnh rừng U Minh hiện ra qua cái nhìn của An.')
mcq(T, 'Chi tiết "Tía nuôi tôi chỉ nghe tôi thở đằng sau lưng ông thôi mà biết" cho thấy điều gì?', ['Tía nuôi tinh ý, quan tâm, thương An', 'Tía nuôi không muốn nhìn An', 'An thở quá to làm phiền mọi người', 'Tía nuôi đang giận An'],
    'Chỉ nghe tiếng thở mà biết An mệt rồi cho cả nhà dừng nghỉ: người cha tinh ý, giàu tình thương.')
tap(T, 'Chạm vào các chi tiết cho thấy Cò thạo việc đi rừng.', 'Cặp chân của nó như bộ giò nai, lội suốt ngày trong rừng, nó chỉ cho An chỗ ong bay và biết đi thật khẽ khi tới gần tổ ong.',
    ['cặp chân như bộ giò nai', 'lội suốt ngày trong rừng', 'chỉ cho An chỗ ong bay', 'đi thật khẽ'], [0, 1, 2, 3],
    'Tất cả chi tiết đều cho thấy Cò sinh ra, lớn lên ở rừng U Minh: dẻo dai, thạo rừng, hiểu tập tính ong.')
sort(T, 'Xếp các chi tiết theo nhân vật.', ['An', 'Cò'],
     ['Hay hỏi: "Kèo là gì, hở má?"', 'Vênh mặt cười khi An chịu thua', 'Reo lên: "Chim đẹp quá, Cò ơi!"', 'Chành môi cười khi An quên lời má dặn', 'Ngước nhìn tổ ong, mắt không rời', 'Đội cái thúng to, nắm tay An lôi đi'],
     [0, 1, 0, 1, 0, 1], 'An hay hỏi, hay reo, quan sát say mê. Cò thạo rừng, tự tin, có chút tinh nghịch.')
mcq(T, 'Nhận xét nào đúng về nhân vật An?', ['Ham học hỏi, quan sát tinh tế, có tâm hồn trong sáng', 'Lười biếng, không thích vào rừng', 'Rất thạo rừng, không cần ai chỉ bảo', 'Kiêu căng, coi thường Cò'],
    'An hay hỏi, nhớ lời má dặn, quan sát và cảm nhận rừng rất tinh tế.')
mcq(T, 'Theo lời má nuôi, vì sao kèo phải chặt từ khoảng giữa tháng Mười một?', ['Để mưa rửa hết mùi sắt và nhánh kèo khô, cũ đi như nhánh khác', 'Vì lúc đó ong đã ngủ đông', 'Vì tháng Mười một hoa tràm nở nhiều nhất', 'Vì lúc đó rừng không có ai'],
    'Kèo còn mùi sắt của dao mới chặt thì ong chúa kị, không đóng tổ. Mưa muộn sẽ rửa mùi sắt.')
fill(T, 'Chọn từ phù hợp theo văn bản.', 'Cách lấy mật bằng "[...]" của người dân U Minh không có trong sách vở An từng nghe kể.', ['gác kèo', 'nuôi thùng', 'đốt tổ', 'bẫy lưới'],
     'An nhận xét: kinh nghiệm nuôi ong trên thế giới không nơi nào nói đến việc lấy mật bằng cách gác kèo.')
mcq(T, 'Qua cái nhìn của An, rừng U Minh hiện lên như thế nào?', ['Vừa hoang sơ vừa giàu có, đầy màu sắc, âm thanh, hương thơm', 'Tối tăm, đáng sợ, không có sự sống', 'Ồn ào như phố chợ', 'Khô cằn, toàn cỏ cháy'],
    'Rừng buổi sáng yên tĩnh, mát lạnh; buổi trưa nắng vàng, chim hót, hương tràm ngây ngất: kì thú, giàu chất thơ.')
mcq(T, 'Đoạn trích giúp em hiểu gì về con người phương Nam?', ['Chất phác, nhân hậu, giỏi nghề, gắn bó với rừng', 'Lạnh lùng, ít quan tâm nhau', 'Chỉ thích sống ở thành phố', 'Sợ rừng, không dám vào rừng'],
    'Tía má nuôi thương An như con, Cò thạo rừng; người dân U Minh có kinh nghiệm "ăn ong" độc đáo.')

# ---------------- Ngàn sao làm việc
T_('v1c', 'Ngàn sao làm việc (Võ Quảng)', 'D1', 'vb', VB,
   'Bài thơ năm chữ. Bạn nhỏ dắt trâu về lúc chiều tối, ngước nhìn bầu trời đầy sao và tưởng tượng các vì sao đang lao động như người nông dân: vó, nơm, đuốc, gàu tát nước.',
   [('Tác giả', 'Võ Quảng (1920 – 2007), quê Quảng Nam (nay thuộc TP Đà Nẵng). Ông viết thơ, truyện, kịch bản phim hoạt hình cho thiếu nhi. Thơ ông giản dị, trong sáng, gợi liên tưởng bất ngờ.'),
    ('Thể thơ, đề tài', 'Thơ năm chữ. Đề tài: tuổi thơ và thiên nhiên.'),
    ('Bố cục', 'Hai khổ đầu: khung cảnh đồng quê chiều tối và cảm nhận của nhân vật "tôi". Bốn khổ sau: bầu trời đêm đầy sao trong trí tưởng tượng.'),
    ('Hình ảnh so sánh', 'Dải Ngân Hà như dòng sông; sao Thần Nông như chiếc vó bằng vàng; các sao nhỏ như tôm cua; sao Hôm như đuốc đèn soi cá; Đại Hùng tinh như chiếc gàu tát nước. Các vì sao được ví với công việc, dụng cụ lao động của nhà nông.')])
T = 'v1c'
mcq(T, 'Bài thơ "Ngàn sao làm việc" thuộc thể thơ nào?', ['Năm chữ', 'Bốn chữ', 'Lục bát', 'Bảy chữ'],
    'Mỗi dòng thơ có năm tiếng, ví dụ: "Bóng chiều toả ra nhanh".')
mcq(T, 'Nhân vật "tôi" trong bài thơ là ai?', ['Một bạn nhỏ ở làng quê đang dắt trâu về', 'Một người lính', 'Một nhà thiên văn học', 'Một người đánh cá ngoài biển'],
    'Câu thơ "Trâu tôi đã ăn no" cho thấy "tôi" là bạn nhỏ chăn trâu ở làng quê.')
mcq(T, 'Cảnh ở hai khổ thơ đầu diễn ra vào thời gian nào?', ['Lúc chiều tối, bóng tối buông nhanh', 'Sáng sớm tinh mơ', 'Giữa trưa nắng gắt', 'Nửa đêm về sáng'],
    '"Bóng chiều toả ra nhanh", đồng quê "bỗng chốc trở tối mò": thời gian chiều tối.')
match(T, 'Nối mỗi vì sao với hình ảnh nó được so sánh.', [('Dải Ngân Hà', 'Dòng sông chảy giữa trời'), ('Sao Thần Nông', 'Chiếc vó bằng vàng'), ('Sao Hôm', 'Đuốc đèn soi cá'), ('Đại Hùng tinh', 'Gàu tát nước bên sông Ngân')],
      'Các so sánh này đều lấy từ công việc và dụng cụ quen thuộc của nhà nông.')
mcq(T, 'Các hình ảnh so sánh trong bài có điểm chung gì?', ['Đều là công việc, dụng cụ lao động của người nông dân', 'Đều là đồ chơi của trẻ em', 'Đều là các loài hoa', 'Đều là phương tiện giao thông'],
    'Vó, nơm, đuốc soi cá, gàu tát nước: bầu trời đêm hiện lên như một cánh đồng đang lao động.')
mcq(T, 'Hình ảnh sao Hôm "như đuốc đèn soi cá" được tạo nên bằng biện pháp tu từ nào?', ['So sánh', 'Nói giảm nói tránh', 'Điệp ngữ', 'Hoán dụ'],
    'Có từ so sánh "như", đối chiếu sao Hôm với đuốc đèn soi cá.')
fill(T, 'Chọn từ phù hợp.', 'Nhan đề "Ngàn sao làm việc" dùng biện pháp [...] vì gán cho các vì sao hoạt động của con người.', ['nhân hoá', 'so sánh', 'liệt kê', 'nói quá'],
     '"Làm việc" vốn là hoạt động của người, nay dùng cho sao: đó là nhân hoá.')
mcq(T, 'Khung cảnh bầu trời đêm hiện lên như thế nào qua trí tưởng tượng của bạn nhỏ?', ['Rộng lớn, tươi vui, rộn rã như một ngày lao động', 'Buồn bã, u ám, đáng sợ', 'Im lìm, không có gì chuyển động', 'Lạnh lẽo, trống trải'],
    'Các vì sao như đang làm việc suốt đêm, "Bên trời thêm rộn rã": không khí vui tươi, rộn ràng.')
mcq(T, 'Trí tưởng tượng trong bài thơ cho thấy điều gì ở nhân vật "tôi"?', ['Tâm hồn trong sáng, gắn bó với làng quê và lao động', 'Sợ bóng tối', 'Muốn rời xa làng quê', 'Không thích công việc nhà nông'],
    'Chỉ người gắn bó với đồng ruộng mới nhìn sao thành vó, nơm, gàu tát nước.')
sort(T, 'Xếp các dòng thơ vào đúng phần của bài.', ['Cảnh đồng quê chiều tối', 'Cảnh bầu trời đêm đầy sao'],
     ['Bóng chiều toả ra nhanh', 'Trâu tôi đã ăn no', 'Sông Ngân Hà nao nao', 'Đón những sao dọc ngang'], [0, 0, 1, 1],
     'Hai khổ đầu tả đồng quê chiều tối; các khổ sau tả bầu trời sao.')
