# -*- coding: utf-8 -*-
# Bộ câu hỏi trắc nghiệm ôn tập Ngữ văn 7 (KNTT) do giáo viên cung cấp: 10 bài × 20 câu.
# Nguồn: data/on_tap_tn.txt (chuyển từ "BỘ CÂU HỎI TRẮC NGHIỆM ÔN TẬP NGỮ VĂN 7.docx").
# Giữ nguyên câu chữ và đáp án của giáo viên, trừ các câu trong FIX: đã đối chiếu SGK Ngữ văn 7 KNTT
# (bản giáo viên đang dạy) và sửa những câu nói về văn bản không có trong sách hoặc có phương án chưa đúng.
# Mỗi câu có thêm lời giải thích ngắn (nút "Tại sao?").
import re, os

_SRC = os.path.join(HERE, 'data', 'on_tap_tn.txt')

def _parse():
    t = open(_SRC, encoding='utf-8').read()
    out = []
    for s in re.split(r'\n(?=TRẮC NGHIỆM ÔN TẬP – BÀI \d+)', t):
        m = re.match(r'TRẮC NGHIỆM ÔN TẬP – BÀI (\d+)\. (.+)', s)
        if not m:
            continue
        qs = []
        for line in s.split('\n'):
            mm = re.match(r'Câu (\d+)\. (.+)', line)
            if not mm:
                continue
            parts = re.split(r'\s(?=[A-D]\. )', mm.group(2))
            qs.append(dict(prompt=parts[0].strip(), options=[p[3:].strip() for p in parts[1:]]))
        ans = []
        for r in re.findall(r'Đáp án\s+((?:[A-D]\s+){9}[A-D])', s):
            ans += r.split()
        for q, a in zip(qs, ans):
            q['answer'] = 'ABCD'.index(a)
        focus = re.search(r'Trọng tâm: (.+)', s)
        out.append(dict(bai=int(m.group(1)), name=m.group(2).strip().title() if m.group(2).isupper() else m.group(2).strip(),
                        focus=focus.group(1).strip() if focus else '', qs=qs))
    return out

# (bài, câu) -> thay thế; lí do ghi kèm để giáo viên đối chiếu
FIX = {
 # SGK của giáo viên dùng "Bồng chanh đỏ" (Đỗ Chu), không có "Bầy chim chìa vôi" -> viết lại theo Bồng chanh đỏ
 (1, 1): dict(prompt='Truyện Bồng chanh đỏ được kể theo ngôi thứ mấy?',
              options=['Ngôi thứ nhất', 'Kết hợp ngôi thứ nhất và thứ hai', 'Ngôi thứ hai', 'Ngôi thứ ba'], answer=0,
              why='Thay "Bầy chim chìa vôi" bằng "Bồng chanh đỏ" cho đúng SGK.'),
 (1, 6): dict(prompt='Thành phần nào trong câu “Một con chim nhỏ màu đỏ rực // bỗng bay bổng lên cao.” được mở rộng bằng cụm danh từ?',
              why='Đổi câu ví dụ sang ngữ liệu Bồng chanh đỏ.'),
 (1, 14): dict(prompt='Từ láy “lom khom” trong câu “Một mình anh lom khom tiến về phía tổ bồng chanh.” có tác dụng:',
               options=['Gợi âm thanh tiếng bước chân', 'Gợi màu sắc của bãi sen', 'Gợi dáng người cúi thấp, thận trọng, rón rén', 'Gợi sự vội vàng, hấp tấp'], answer=2,
               why='Đổi ngữ liệu "xiên xiết" (Bầy chim chìa vôi) sang Bồng chanh đỏ.'),
 (1, 15): dict(prompt='Từ láy “thin thít” trong câu “Nó nằm im thin thít trong lòng bàn tay tôi.” gợi tả:',
               options=['Sự hung dữ', 'Sự to lớn', 'Sự im lặng hoàn toàn vì sợ hãi', 'Sự mạnh mẽ'], answer=2,
               why='Đổi ngữ liệu "bé bỏng" (Bầy chim chìa vôi) sang Bồng chanh đỏ.'),
 (1, 16): dict(prompt='Câu “Bùn dưới chân tôi kêu lép bép.” có bao nhiêu từ láy?',
               why='"thảm thiết" là từ Hán Việt, xếp vào từ láy dễ gây tranh cãi; đổi sang câu có từ láy rõ ràng.'),
 (1, 19): dict(prompt='Chi tiết anh Hiền thả con bồng chanh về tổ vì “chúng nó còn có con nhỏ” thể hiện điều gì?',
               options=['Anh không còn thích chim nữa', 'Anh sợ bị bố mắng', 'Anh sợ con chim mổ tay', 'Tình yêu thương, lòng trắc ẩn với loài vật'], answer=3,
               why='Thay chi tiết Mên, Mon (Bầy chim chìa vôi) bằng chi tiết Bồng chanh đỏ.'),
 # phương án đúng thực ra là so sánh ("A là B"), không có trong 4 lựa chọn
 (2, 12): dict(options=['Nhân hóa', 'Nói quá', 'So sánh', 'Liệt kê'], answer=2,
               why='"Lời ru là tấm chăn" có đủ vế A, từ so sánh "là", vế B nên là so sánh; đổi phương án C.'),
 (2, 10): dict(prompt='Tác dụng của nói giảm nói tránh trong câu thơ “Anh không về nữa” (Đồng dao mùa xuân) là:',
               why='Bỏ chỗ dẫn "câu 9" vì câu hỏi được trộn thứ tự.'),
 (4, 14): dict(prompt='Tác dụng của điệp ngữ “Ta làm” trong đoạn “Ta làm con chim hót / Ta làm một cành hoa” là:',
               why='Bỏ chỗ dẫn "câu 13" vì câu hỏi được trộn thứ tự.'),
 # SGK: "Con mối và con kiến" là truyện thơ (dòng 6, 8, 7 chữ đan xen)
 (6, 2): dict(options=['Được kể bằng thơ', 'Được kể bằng văn xuôi', 'Có nhân vật là con người', 'Không có bài học'],
              why='Đổi "thơ song thất lục bát" thành "được kể bằng thơ" cho chắc chắn.'),
 (7, 2): dict(options=['Hai vạn dặm dưới biển', 'Tinh vân Tiên Nữ', 'Đất rừng phương Nam', 'Robinson Crusoe'],
              why='Tên tác phẩm theo SGK: Hai vạn dặm dưới biển.'),
 # SGK của giáo viên có "Du hành tới tương lai", không có văn bản của Hà Thủy Nguyên
 (7, 5): dict(prompt='Trong Du hành tới tương lai (trích Cỗ máy Thời Gian), nhân vật đi tới tương lai bằng phương tiện nào?',
              options=['Tàu vũ trụ', 'Tàu ngầm', 'Cỗ máy thời gian', 'Khinh khí cầu'], answer=2,
              why='Thay văn bản của Hà Thủy Nguyên bằng "Du hành tới tương lai" cho đúng SGK.'),
 (7, 11): dict(prompt='Trong đoạn “Nét Len là thợ săn cá voi tài giỏi. Anh có đôi mắt tinh tường.”, từ “Anh” thay thế cho “Nét Len”, đó là phép:',
               why='Bỏ chỗ dẫn "câu 10" vì câu hỏi được trộn thứ tự.'),
 (10, 2): dict(options=['Cuộc chạm trán trên đại dương', 'Con mối và con kiến', 'Hãy cầm lấy và đọc', 'Bồng chanh đỏ'],
               why='Đổi phương án "Bầy chim chìa vôi" thành "Bồng chanh đỏ".'),
}

TIPS = {
 1: ['Người kể xưng “tôi” (Hoài) và là nhân vật trong truyện, nên truyện kể theo ngôi thứ nhất.',
     'Đi lấy mật trích từ tiểu thuyết Đất rừng phương Nam của Đoàn Giỏi.',
     'Người kể xưng “tôi” là bé An, đứa trẻ được gia đình thằng Cò nhận nuôi.',
     'Mỗi dòng có năm tiếng (“Bóng chiều toả ra nhanh”), nên là thơ năm chữ.',
     'Cả ba văn bản đều viết về trải nghiệm tuổi thơ gắn với thiên nhiên: đầm sen, rừng tràm, bầu trời sao.',
     'Chủ ngữ “Một con chim nhỏ màu đỏ rực” có danh từ trung tâm “chim”, là cụm danh từ.',
     '“Ngồi cả ngày” đứng đầu câu, ngăn cách bằng dấu phẩy, là trạng ngữ; có động từ trung tâm “ngồi” nên là cụm động từ.',
     '“một thảm nhung khổng lồ” có danh từ trung tâm “thảm nhung”, phụ ngữ trước “một”, phụ ngữ sau “khổng lồ”: cụm danh từ.',
     'Trạng ngữ “Vào một buổi sáng sương mù dày đặc” gồm nhiều từ, là cụm từ. Câu B chỉ có trạng ngữ một từ “Sáng”.',
     'Mở rộng thành phần câu bằng cụm từ giúp câu nêu thông tin cụ thể, đầy đủ hơn.',
     '“một dải ngân hà” có danh từ làm trung tâm, kèm số từ “một” phía trước, là cụm danh từ.',
     '“bâng khuâng” lặp phần vần “âng”, hai tiếng không tách nghĩa riêng: từ láy.',
     'Xấu xí, than thở, háo hức đều lặp phụ âm đầu (x, th, h): từ láy bộ phận. Các dãy khác lẫn từ ghép hoặc từ láy toàn bộ.',
     '“lom khom” gợi dáng anh Hiền cúi thấp, bước rón rén, thận trọng khi tiến lại tổ chim.',
     '“im thin thít” gợi sự im lặng hoàn toàn: con chim đang rất sợ hãi.',
     'Chỉ có “lép bép” là từ láy (lặp vần “ep”), mô phỏng tiếng bùn dưới chân.',
     '“rừng núi” do hai tiếng có nghĩa ghép lại, là từ ghép. Ba từ kia là từ láy.',
     'Ngàn sao được tả biết “vui”, biết “làm việc” như con người: nhân hóa.',
     'Anh Hiền thả chim vì thương “vợ chồng nó” còn con nhỏ: lòng trắc ẩn, tình yêu với loài vật.',
     'Câu A có chủ ngữ là cụm danh từ “Những tia nắng sớm” và từ láy “lấp lánh”. Câu C có từ láy nhưng chủ ngữ không được mở rộng.'],
 2: ['Đồng dao mùa xuân là bài thơ của Nguyễn Khoa Điềm.',
     'Mỗi dòng có bốn tiếng (“Có một người lính / Đi vào núi xanh”): thơ bốn chữ.',
     'Mỗi dòng của Gặp lá cơm nếp có năm tiếng: thơ năm chữ.',
     'Trở gió viết về gió chướng, ngọn gió báo Tết sắp về ở miền Tây Nam Bộ.',
     'Thơ bốn chữ thường ngắt nhịp 2/2, âm điệu đều như đồng dao.',
     'Vần gieo ở cuối dòng là vần chân; vần gieo giữa dòng là vần lưng.',
     'Nói giảm nói tránh dùng cách nói tế nhị, uyển chuyển để tránh gây đau buồn, ghê sợ hoặc thiếu lịch sự.',
     '“đi xa mãi mãi” là cách nói tránh từ “chết”.',
     '“Anh không về nữa” nói tránh sự hi sinh của người lính.',
     'Cách nói tránh làm vơi nỗi đau mất mát, thể hiện sự trân trọng, xót thương người lính trẻ.',
     '“chạy nhanh như gió” là so sánh có tính phóng đại, không phải nói giảm nói tránh.',
     '“Lời ru là tấm chăn” có đủ vế A (lời ru), từ so sánh “là”, vế B (tấm chăn): so sánh, không phải ẩn dụ.',
     'Có từ so sánh “như”: cánh buồm được so với đàn bướm múa lượn.',
     'Ở đây “lặng lẽ” là im lặng, âm thầm, không ồn ào.',
     'Lời giải thích nêu khái niệm mà từ “ba lô” biểu thị: vật gì, làm bằng gì, dùng thế nào.',
     'Bài thơ thể hiện niềm tiếc thương, biết ơn, trân trọng người lính trẻ đã hi sinh.',
     'Hương lá cơm nếp gợi nỗi nhớ mẹ, nhớ quê, nhớ nồi xôi mẹ nấu.',
     'Gió chướng về, “tôi” vừa buồn vì năm cũ sắp qua, vừa náo nức mong Tết: tâm trạng ngổn ngang.',
     'Trở gió là tản văn: bài văn xuôi ngắn ghi lại cảm xúc, suy nghĩ của người viết.',
     '“Nắng reo” gán hoạt động của người cho nắng: nhân hóa.'],
 3: ['Người kể xưng “tôi” là cậu bé, nhân vật trong truyện: ngôi thứ nhất.',
     'Phần đầu do người họa sĩ kể, sau đó An-tư-nai trực tiếp kể; cả hai đều xưng “tôi”.',
     'Thay đổi người kể giúp câu chuyện được nhìn từ nhiều điểm nhìn, chân thực, hấp dẫn hơn.',
     'Quê hương của Tế Hanh viết về làng chài ven biển, nơi “dân trai tráng bơi thuyền đi đánh cá”.',
     'Số từ chỉ số lượng (một, hai…) hoặc thứ tự (thứ nhất, thứ hai…) của sự vật.',
     '“thứ nhất” chỉ vị trí, thứ tự của bàn: số từ chỉ thứ tự.',
     '“dăm” chỉ số lượng không chính xác (khoảng năm): số từ chỉ số lượng ước chừng.',
     'Ba, bảy, sáu là số từ; trong thành ngữ chúng mang nghĩa ước lệ, chỉ số nhiều.',
     'Có ba số từ chỉ số lượng: một (chiếc áo), hai (hàng cúc), ba (vạch).',
     'Phó từ là hư từ, đi kèm danh từ, động từ, tính từ để bổ sung ý nghĩa cho chúng.',
     '“vẫn” đi kèm tính từ “trong vắt”, bổ sung ý nghĩa tiếp diễn: phó từ.',
     '“vẫn còn” cho biết trạng thái tiếp tục kéo dài: nhụy vẫn giữ hương.',
     '“rất” bổ sung ý nghĩa mức độ cho tính từ, động từ.',
     '“mọi” đứng trước danh từ “học trò”: phó từ đi kèm danh từ. “đều”, “rất” đi kèm động từ.',
     '“đã” cho biết việc xảy ra trước: ý nghĩa thời gian (quá khứ).',
     '“lên” đi sau động từ “ngoi”, chỉ hướng của hoạt động: phó từ chỉ hướng.',
     'Nhắm mắt cảm nhận bằng mùi hương, cậu bé thấy khu vườn lớn hơn, hoa thơm hơn.',
     'Thầy Đuy-sen bế, cõng từng học trò nhỏ qua dòng suối lạnh: tình thương và sự chăm lo của thầy.',
     'Con thuyền được tả như người (“mỏi”, “nằm”, “nghe”); vị muối được “nghe”: nhân hóa kết hợp chuyển đổi cảm giác.',
     '“một lòng” nghĩa là cùng chung, đồng lòng, không chỉ số lượng.'],
 4: ['Thanh Hải viết bài thơ tháng 11/1980, khi đang nằm trên giường bệnh, ít lâu trước khi mất.',
     'Mùa xuân nho nhỏ viết theo thể thơ năm chữ.',
     'Gò Me phối hợp nhiều dòng dài ngắn khác nhau, không theo luật một thể cố định: thơ tự do.',
     'Văn bản của Vũ Quần Phương phân tích, bàn về bài thơ Đường núi: nghị luận văn học.',
     'Thơ trữ tình bắt nguồn từ tình cảm, cảm xúc của người viết.',
     'Ngữ cảnh gồm bối cảnh ngôn ngữ (câu, đoạn trước sau) và bối cảnh ngoài ngôn ngữ (thời gian, nơi chốn, người nói, người nghe…).',
     'Từ đa nghĩa chỉ hiểu đúng khi đặt trong ngữ cảnh cụ thể.',
     '“Lộc” là cành lá ngụy trang trên lưng người lính, đồng thời gợi sức sống, hi vọng của mùa xuân.',
     '“chân núi” là phần dưới cùng của núi: nghĩa chuyển của từ “chân”.',
     '“ngọt” ở đây là nghĩa chuyển: lời nói êm dịu, dễ nghe.',
     'Có từ so sánh “như”: cánh buồm được so với đàn bướm.',
     'Trái non được tả biết “thách thức” kẻ thù như con người: nhân hóa.',
     'Cụm “Ta làm” được lặp ở đầu các dòng thơ: điệp ngữ.',
     'Điệp “Ta làm” nhấn mạnh ước nguyện được hóa thân, cống hiến lặng lẽ cho đời.',
     '“Mùa xuân nho nhỏ” là ẩn dụ cho phần tốt đẹp nhất mỗi người góp cho đời, một cách khiêm nhường.',
     'Tiếng gọi “ơi”, câu hỏi “chi mà” bộc lộ trực tiếp niềm say sưa của nhà thơ trước mùa xuân.',
     'Gò Me có hàng me, tre thổi sáo, chim cu gáy, võng mẹ đưa. “Đoàn thuyền ra khơi” thuộc bài Quê hương.',
     'Chiều biên giới là thơ năm chữ, thường ngắt nhịp 2/3 hoặc 3/2.',
     '“xao xuyến” và “bồi hồi” đều chỉ cảm xúc rung động, khó yên trong lòng.',
     'Từ trong thơ thường mang nhiều lớp nghĩa, cần dựa vào ngữ cảnh để hiểu.'],
 5: ['Tháng Giêng, mơ về trăng non rét ngọt là tùy bút của Vũ Bằng.',
     'Vũ Bằng nhớ mùa xuân Bắc Việt, mùa xuân của Hà Nội.',
     'Tác giả viết: yêu nhất mùa xuân “vào khoảng sau ngày rằm tháng Giêng”.',
     'Chuyện cơm hến là tản văn của Hoàng Phủ Ngọc Tường.',
     'Tác giả trân trọng món cơm hến, mong giữ gìn nét văn hóa ẩm thực của quê hương.',
     'Trong tiếng Tày, Nùng, “lồng tồng” nghĩa là xuống đồng.',
     'Tùy bút và tản văn đều là văn xuôi ghi điều có thật, thể hiện trực tiếp cái tôi của người viết.',
     'Phần giữa hai dấu gạch ngang giải thích cho “mùa xuân của tôi”.',
     'Dấu gạch ngang đầu dòng đánh dấu lời nói trực tiếp của nhân vật.',
     'Dấu gạch ngang nối hai địa danh “Hà Nội – Huế” thành một liên danh.',
     'Phần “món ăn bình dân của người Huế” giải thích cho “Cơm hến”.',
     'Từ ngữ địa phương chỉ dùng ở một hoặc một số vùng nhất định.',
     '“mạ” (miền Trung) nghĩa là mẹ.',
     '“tía” (Nam Bộ) nghĩa là cha.',
     '“trái thơm” (Nam Bộ) là quả dứa.',
     '“ni” là này, “tê” là kia: “bên ni, bên tê” là bên này, bên kia.',
     'Từ địa phương tô đậm màu sắc vùng miền, làm nhân vật, cảnh vật chân thực, gần gũi.',
     'Đơn từ là văn bản hành chính, cần dùng từ toàn dân để ai cũng hiểu.',
     'Mưa riêu riêu (nhìn), gió lành lạnh (da cảm nhận), tiếng nhạn kêu (nghe): thị giác, xúc giác, thính giác.',
     '“riêu riêu” lặp lại toàn bộ tiếng: từ láy.'],
 6: ['Truyện ngụ ngôn ngắn gọn, mượn chuyện loài vật, đồ vật hoặc con người để nêu bài học.',
     'Con mối và con kiến (Nam Hương) là truyện ngụ ngôn bằng thơ; Đẽo cày giữa đường kể bằng văn xuôi.',
     'Anh nông dân ai bảo gì cũng làm theo nên hỏng việc: biết lắng nghe nhưng phải có chính kiến.',
     'Trong bản của Trang Tử, ếch khoe với con rùa ở biển Đông và được rùa kể về biển rộng.',
     'Con hổ có nghĩa của Vũ Trinh là truyện trung đại Việt Nam.',
     'Ba con vật kéo xe mỗi con một hướng nên xe đứng yên: làm việc chung cần đồng lòng.',
     'Tục ngữ là câu nói dân gian ngắn gọn, có nhịp điệu, hình ảnh, đúc kết kinh nghiệm.',
     'Câu tục ngữ đúc kết kinh nghiệm đoán thời tiết qua sao trên trời: nhóm thiên nhiên.',
     'Thành ngữ là cụm từ cố định, biểu thị một ý nghĩa hoàn chỉnh, thường giàu hình ảnh.',
     '“Ếch ngồi đáy giếng” là cụm từ chưa thành câu: thành ngữ. Ba câu còn lại là tục ngữ.',
     'Thành ngữ chỉ người hiểu biết hạn hẹp nhưng lại tự cao.',
     'Cá sấu “khóc” khi ăn mồi: thành ngữ chỉ sự khóc lóc giả dối.',
     '“Một nắng hai sương” chỉ công việc vất vả, dãi nắng dầm sương của người nông dân.',
     '“Ăn cháo đá bát” chỉ kẻ vô ơn, phản bội người đã giúp mình.',
     'Nói quá phóng đại mức độ, quy mô, tính chất của sự vật để nhấn mạnh, gây ấn tượng.',
     '“sỏi đá cũng thành cơm” phóng đại sức lao động của con người: nói quá.',
     '“nghiêng nước nghiêng thành” là nói quá, ca ngợi vẻ đẹp tuyệt sắc.',
     'Nói quá có mục đích nghệ thuật; nói khoác nhằm khoe khoang, làm người nghe tin điều sai.',
     'Truyện mượn chuyện con hổ biết đền ơn để nói về đạo làm người.',
     'Có từ “như” (so sánh) và hình ảnh mồ hôi “như mưa” được phóng đại (nói quá).'],
 7: ['Truyện khoa học viễn tưởng kể về điều có thể xảy ra trong tương lai, dựa trên giả thuyết khoa học và trí tưởng tượng.',
     'Đoạn trích lấy từ tiểu thuyết Hai vạn dặm dưới biển của Giuyn Véc-nơ.',
     'Người kể xưng “tôi” là giáo sư A-rôn-nác.',
     '“Quái vật” hóa ra là chiếc tàu ngầm bằng thép của thuyền trưởng Nê-mô.',
     'Nhân vật đi tới tương lai bằng cỗ máy thời gian do chính ông chế tạo.',
     'Hồ Khanh từng là thợ sơn tràng: người khai thác sản vật rừng theo lối thủ công.',
     'Mạch lạc là sự thống nhất về chủ đề và trình tự hợp lí giữa các câu, các đoạn.',
     'Liên kết thể hiện qua phương tiện ngôn ngữ: phép lặp, phép thế, phép nối…',
     'Cụm “Trò chơi” được lặp lại ở câu sau: phép lặp.',
     '“Vì vậy” là từ ngữ nối, thể hiện quan hệ kết quả: phép nối.',
     '“Anh” thay cho “Nét Len” ở câu trước: phép thế.',
     'Đánh dấu bộ phận chú thích là công dụng của dấu gạch ngang, không phải dấu chấm lửng.',
     'Dấu chấm lửng thể hiện lời ngập ngừng, ngắt quãng, gợi suy tư.',
     'Dấu chấm lửng cho biết còn nhiều sinh vật biển chưa kể hết.',
     'Dấu chấm lửng làm giãn nhịp, chuẩn bị cho điều bất ngờ: quái vật là tàu ngầm.',
     'Lời nói đứt quãng “con… con quái vật…” cho thấy sự ngập ngừng vì sợ hãi.',
     'Trình tự: phát hiện cửa hang năm 1990 (2), nhiều năm sau tìm lại lối vào (4), dẫn đoàn thám hiểm (1), công bố năm 2009 (3).',
     'Các câu có từ ngữ nối với nhau nhưng nói về chủ đề không liên quan thì đoạn văn không mạch lạc.',
     'Dấu ấn Hồ Khanh kể các mốc sự kiện theo trình tự thời gian.',
     'Tính khoa học đến từ giả thuyết, phát minh có cơ sở khoa học như tàu ngầm.'],
 8: ['Bản đồ dẫn đường là thư người ông viết cho cháu Sam.',
     '“Bản đồ” là cách mỗi người nhìn thế giới, nhìn người khác và nhìn chính mình.',
     'Hãy cầm lấy và đọc đưa ra ý kiến, lí lẽ, bằng chứng về việc đọc sách: văn bản nghị luận.',
     'Văn bản bàn về giá trị của sách và việc đọc sách.',
     'Bằng chứng là sự việc, số liệu, dẫn chứng cụ thể làm sáng tỏ lí lẽ.',
     'Nói với con là lời người cha nói với con.',
     'Phép lặp: lặp lại ở câu sau từ ngữ đã có ở câu trước.',
     'Phép thế: dùng đại từ, từ đồng nghĩa… ở câu sau thay cho từ ngữ ở câu trước.',
     '“Ông ta” ở câu sau thay cho “người lái buôn”: phép thế.',
     '“tham lam”, “thói xấu” được lặp lại ở câu sau: phép lặp.',
     '“Ông” thay cho “Chàng thanh niên Lỗ Tấn”: phép thế.',
     '“Tuy nhiên, vì vậy, ngoài ra” là từ ngữ nối, dùng trong phép nối.',
     'Thuật ngữ biểu thị khái niệm khoa học, công nghệ, thường dùng trong văn bản khoa học.',
     'Mỗi thuật ngữ biểu thị một khái niệm và không mang sắc thái biểu cảm.',
     'Phân số, diện tích, chu vi là khái niệm của môn Toán.',
     'Ngôi kể, cụm động từ, từ Hán Việt là thuật ngữ môn Ngữ văn.',
     'Câu B định nghĩa nước theo hóa học: “nước” được dùng như thuật ngữ.',
     'Hình ảnh con chập chững tập đi, bước tới cha, tới mẹ trong vòng tay yêu thương.',
     'Cha mong con sống vững vàng, tự tin, không bao giờ nhỏ bé trước khó khăn.',
     '“Sách” được lặp lại (phép lặp) và “Tuy nhiên” nối câu (phép nối).'],
 9: ['Thủy tiên tháng Một bàn về biến đổi khí hậu, sự bất thường của Trái Đất.',
     'Cách gọi ấy gợi quá trình nóng dần đều đặn, trong khi khí hậu biến đổi phức tạp, cực đoan.',
     'Văn bản giới thiệu quy tắc, luật lệ của một lễ hội: văn bản thông tin.',
     'Lễ rửa làng nhằm cầu bình an, xua đuổi điều không may cho dân làng.',
     'Văn bản thông tin không triển khai theo vần, nhịp thơ.',
     'Cước chú là phần chú thích, thường ở cuối trang, giải thích từ ngữ hoặc bổ sung thông tin.',
     'Tài liệu tham khảo là danh mục sách, báo, trang web… người viết đã dùng.',
     'Cước chú giúp người đọc hiểu rõ từ ngữ, thông tin cần thiết.',
     'Ghi tài liệu tham khảo cho thấy thông tin chính xác, đáng tin và tôn trọng bản quyền.',
     '“tiên” trong tiên phong, tiên đoán, tiên lượng nghĩa là trước.',
     '“trường” trong trường kì, trường sinh, trường thành nghĩa là dài.',
     '“thủy” trong thủy sản, thủy điện, thủy triều nghĩa là nước.',
     '“hữu” trong hữu ích, hữu hạn, hữu hiệu nghĩa là có.',
     '“Thái Sơn” gồm hai yếu tố Hán Việt (thái: lớn, sơn: núi). Các cụm khác ghép tiếng Hán Việt với từ thuần Việt (cha, mẹ).',
     'Hoang mạc là vùng đất hoang rộng lớn, khô hạn, hầu như không có cây cối, người ở.',
     '“khí hậu” là từ Hán Việt.',
     'Khí hậu là tình trạng thời tiết đặc trưng, lặp lại ở một vùng trong thời gian dài.',
     '“thư” trong thư viện, thư pháp, thư tịch nghĩa là sách, chữ viết.',
     'Hoa thủy tiên nở vào tháng Một là bằng chứng mở đầu cho sự bất thường của thời tiết.',
     'Bản tin cho thấy hoa anh đào gắn bó mật thiết với đời sống, văn hóa người dân.'],
 10: ['Dự án đọc gồm ba giai đoạn: khởi động, thực hiện, báo cáo và đánh giá.',
      'Con mối và con kiến cùng thể loại truyện ngụ ngôn với Đẽo cày giữa đường.',
      'Lễ rửa làng của người Lô Lô là văn bản thông tin.',
      'Tùy bút và tản văn đều thể hiện trực tiếp cái tôi, tình cảm của người viết.',
      'Chủ ngữ “Những học sinh chăm chỉ của lớp em” là cụm danh từ.',
      '“chưa được tốt lắm” là cách nói tránh “học kém”.',
      '“nặng như cả trái núi” phóng đại sức nặng của chiếc túi: nói quá.',
      '“vẫn, còn, mãi” đi kèm động từ “nhớ”, bổ sung ý nghĩa tiếp diễn, thời gian.',
      '“ba mươi lăm” chỉ số lượng bạn: số từ chỉ số lượng.',
      'Nghĩa của “lộc” trong câu thơ phải dựa vào ngữ cảnh mới hiểu đúng.',
      'Phần “nơi em yêu thích nhất” giải thích cho “Thư viện trường”.',
      'Dấu chấm lửng cho biết còn nhiều loại sách chưa kể hết.',
      '“mô” (miền Trung) nghĩa là đâu.',
      '“Chân cứng đá mềm” chỉ ý chí, sức mạnh vượt qua mọi gian khó.',
      '“Đọc sách” được lặp lại (phép lặp) và “Vì vậy” nối câu (phép nối).',
      'Mạch lạc là sự thống nhất về chủ đề và trình tự hợp lí giữa các câu, các đoạn.',
      '“thư” trong thư viện nghĩa là sách.',
      'Thuật ngữ biểu thị khái niệm khoa học, không có tính biểu cảm.',
      'Số từ chỉ số lượng hoặc thứ tự của sự vật.',
      'Lí lẽ là lời giải thích, phân tích làm sáng tỏ ý kiến; bằng chứng là dẫn chứng cụ thể.'],
}

ONTAP_FIXED = []   # để báo cáo: (bài, câu, lí do)
for b in _parse():
    n = b['bai']
    key = 'ot%d' % n
    TOPICS[key] = dict(name='Ôn tập Bài %d: 20 câu trắc nghiệm' % n, isl='D%d' % n, zone='on', area='Đọc hiểu văn bản',
                       key='Ôn tập tổng hợp Bài %d' % n,
                       theory=[('Trọng tâm ôn tập', '• ' + '\n• '.join(x.strip() for x in b['focus'].split(';')))] if b['focus'] else [],
                       src='Bộ câu hỏi trắc nghiệm ôn tập Ngữ văn 7 (giáo viên)')
    for i, q in enumerate(b['qs'], 1):
        f = FIX.get((n, i))
        if f:
            q = {**q, **{k: v for k, v in f.items() if k != 'why'}}
            ONTAP_FIXED.append((n, i, f['why']))
        opts = q['options']; a = q['answer']
        mcq(key, q['prompt'], [opts[a]] + [o for j, o in enumerate(opts) if j != a], TIPS[n][i - 1])
        Q[-1]['tag'] = 'Ôn tập Bài %d · câu %d' % (n, i)
        Q[-1]['src'] = 'otap'
        Q[-1]['bai'] = n
        Q[-1]['no'] = i
        # giữ thứ tự phương án như đề gốc khi đưa vào đề kiểm tra (A, B, C, D)
        stored = [opts[a]] + [o for j, o in enumerate(opts) if j != a]
        Q[-1]['orig'] = [stored.index(o) for o in opts]

# gắn chủ đề ôn tập vào cuối danh sách của mỗi đảo Bài 1–10
for _i in ISLANDS:
    _k = 'ot%d' % _i['n'] if not _i.get('bonus') else None
    if _k in TOPICS and _k not in _i.setdefault('topics', []):
        _i['topics'].append(_k)
        _i.pop('soon', None)
