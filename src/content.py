# -*- coding: utf-8 -*-
"""Nội dung web Hành trình Tiếng Việt 7 (SGK Ngữ văn 7 – Kết nối tri thức).
Câu hỏi do Claude soạn theo kiến thức SGK; ngữ liệu chủ yếu là câu tự viết, ca dao, thơ cổ."""
import json, re

ISLANDS = [
 dict(id='D1', n=1, name='Bầu trời tuổi thơ', c='#0f9e99', topics=['k1','v1a','v1b','v1c','tn','tl','tc','b01']),
 dict(id='D2', n=2, name='Khúc nhạc tâm hồn', c='#ef6448', topics=['k2','v2a','v2b','v2c','ngt','bt','ng','b02']),
 dict(id='D3', n=3, name='Cội nguồn yêu thương', c='#4656d8', topics=['k3','v3a','v3b','v3c','st','pt','b03','b04']),
 dict(id='D4', n=4, name='Giai điệu đất nước', c='#e09a12', topics=['k4','v4a','v4b','v4c','nc','dn','bt4','b05','b06']),
 dict(id='D5', n=5, name='Màu sắc trăm miền', c='#b0408a', topics=['b07']),
 dict(id='D6', n=6, name='Bài học cuộc sống', c='#2f8f4e', topics=['b08','b09']),
 dict(id='D7', n=7, name='Thế giới viễn tưởng', c='#3a6fb0', topics=['b10','b11']),
 dict(id='D8', n=8, name='Trải nghiệm để trưởng thành', c='#c4572e', topics=['b12']),
 dict(id='D9', n=9, name='Hoà điệu với tự nhiên', c='#5d8c2e', topics=['b13']),
 dict(id='D10', n=10, name='Trang sách và cuộc sống', c='#7a5af0', soon=['Chờ SGK đầy đủ']),
 dict(id='TT', n=0, name='Đảo Tu từ (luyện thêm)', c='#d4a106', topics=['tt1','tt2','tt3','tt4'], bonus=True),
 dict(id='LD', n=0, name='Đảo Luyện đề', c='#c2410c', topics=['de1','de2','de3','b14','b15'], bonus=True, short='LĐ'),
]

# mảng năng lực cho biểu đồ radar
AREAS = ['Từ vựng', 'Câu & từ loại', 'Biện pháp tu từ', 'Đọc hiểu văn bản', 'Tri thức Ngữ văn']

TOPICS = {
 'tn': dict(name='Mở rộng trạng ngữ bằng cụm từ', isl='D1', area='Câu & từ loại',
   key='Trạng ngữ có thể là một từ hoặc một cụm từ. Mở rộng trạng ngữ bằng cụm từ giúp thông tin về thời gian, nơi chốn, nguyên nhân, mục đích… cụ thể hơn.',
   theory=[('Trạng ngữ là gì?','Trạng ngữ là thành phần phụ của câu, thường đứng đầu câu và ngăn cách bằng dấu phẩy. Trạng ngữ nêu thời gian, nơi chốn, nguyên nhân, mục đích, phương tiện… của sự việc.'),
           ('Trạng ngữ là một từ hoặc cụm từ','Ví dụ: "Sáng, em đi học." (trạng ngữ là một từ) – "Sáng sớm mùa đông, em đi học." (trạng ngữ là cụm từ).'),
           ('Tác dụng của việc mở rộng','Trạng ngữ được mở rộng cung cấp thông tin cụ thể, chi tiết hơn, giúp câu văn sinh động và giàu hình ảnh.')]),
 'tl': dict(name='Từ láy', isl='D1', area='Từ vựng',
   key='Từ láy có các tiếng lặp lại âm, vần hoặc cả âm và vần. Từ láy giúp gợi hình ảnh, âm thanh, cảm xúc sinh động.',
   theory=[('Từ láy là gì?','Từ láy là từ phức có các tiếng giống nhau về âm, về vần hoặc cả âm và vần.'),
           ('Hai loại từ láy','Láy toàn bộ: lặp lại cả tiếng (xanh xanh, có khi đổi thanh điệu: nho nhỏ, đo đỏ). Láy bộ phận: lặp âm đầu (lấp lánh, xinh xắn) hoặc lặp vần (lao xao, bồn chồn).'),
           ('Tác dụng','Từ láy gợi tả hình dáng, âm thanh, màu sắc, cảm xúc một cách sinh động, tăng sức biểu cảm cho câu văn, câu thơ.')]),
 'tc': dict(name='Mở rộng chủ ngữ, vị ngữ bằng cụm từ', isl='D1', area='Câu & từ loại',
   key='Chủ ngữ và vị ngữ (thành phần chính) có thể là một từ hoặc cụm từ. Mở rộng chúng bằng cụm từ giúp sự vật, hoạt động hiện lên cụ thể, sinh động.',
   theory=[('Thành phần chính của câu','Chủ ngữ nêu sự vật được nói đến (trả lời câu hỏi Ai? Cái gì? Con gì?). Vị ngữ nêu hoạt động, trạng thái, đặc điểm (Làm gì? Thế nào? Là gì?).'),
           ('Mở rộng bằng cụm từ','"Gió thổi." → "Những cơn gió mùa thu se lạnh khẽ thổi qua hàng cây." Chủ ngữ và vị ngữ đều được mở rộng thành cụm từ.'),
           ('Tác dụng','Câu có thành phần chính được mở rộng cho biết thêm số lượng, đặc điểm, cách thức… làm sự vật, hoạt động hiện lên rõ nét.')]),
 'ngt': dict(name='Nói giảm nói tránh', isl='D2', area='Biện pháp tu từ',
   key='Nói giảm nói tránh là cách nói tế nhị, uyển chuyển để tránh gây cảm giác đau buồn, nặng nề hoặc để giữ phép lịch sự.',
   theory=[('Nói giảm nói tránh là gì?','Là biện pháp tu từ dùng cách diễn đạt tế nhị, uyển chuyển, tránh gây cảm giác quá đau buồn, ghê sợ, nặng nề; tránh thô tục, thiếu lịch sự.'),
           ('Các cách thường dùng','1) Dùng từ đồng nghĩa, nhất là từ Hán Việt: chết → từ trần, tạ thế, quy tiên. 2) Nói vòng: "Con cần cố gắng hơn nữa" thay cho "Con học kém". 3) Phủ định từ trái nghĩa: "không đẹp" thay cho "xấu".'),
           ('Khi nào không nên dùng','Khi cần phê bình nghiêm khắc, nói thẳng đúng mức độ sự thật, hoặc khi cần thông tin chính xác, trung thực (ví dụ cảnh báo nguy hiểm).')]),
 'bt': dict(name='So sánh, nhân hoá, điệp ngữ', isl='D2', area='Biện pháp tu từ',
   key='So sánh: đối chiếu hai sự vật có nét giống nhau. Nhân hoá: gọi, tả vật như người. Điệp ngữ: lặp lại từ ngữ để nhấn mạnh, tạo nhịp điệu.',
   theory=[('So sánh','Đối chiếu sự vật này với sự vật khác có nét tương đồng (từ so sánh: như, là, tựa, hơn, chẳng bằng…). Giúp hình ảnh cụ thể, gợi cảm.'),
           ('Nhân hoá','Gọi hoặc tả con vật, đồ vật, cây cối bằng từ ngữ vốn dùng cho người (bác chổi, chị gió, cây đứng trầm ngâm…). Làm sự vật gần gũi, có hồn.'),
           ('Điệp ngữ','Lặp lại một từ, cụm từ hoặc cả câu để nhấn mạnh ý, tạo nhịp điệu, tăng sức biểu cảm.')]),
 'ng': dict(name='Nghĩa của từ ngữ', isl='D2', area='Từ vựng',
   key='Một từ có thể có nghĩa gốc và nghĩa chuyển. Muốn hiểu đúng nghĩa, phải đặt từ trong ngữ cảnh (các từ đi kèm, câu, đoạn).',
   theory=[('Nghĩa gốc và nghĩa chuyển','Nghĩa gốc là nghĩa ban đầu của từ. Nghĩa chuyển được hình thành từ nghĩa gốc. Ví dụ "chân": chân người (gốc) – chân bàn, chân núi (chuyển).'),
           ('Dựa vào ngữ cảnh','"Xuân" trong "mùa xuân" chỉ mùa đầu năm; trong "tuổi xuân" chỉ tuổi trẻ. Các từ đi kèm giúp ta xác định nghĩa.'),
           ('Trong thơ văn','Nhà thơ thường dùng từ theo nghĩa chuyển để tạo hình ảnh và gợi cảm xúc mới mẻ.')]),
 'tt1': dict(name='So sánh, ẩn dụ, hoán dụ', isl='TT', area='Biện pháp tu từ', key='', theory=[]),
 'tt2': dict(name='Nhân hoá, vật hoá, nói quá, nói giảm', isl='TT', area='Biện pháp tu từ', key='', theory=[]),
 'tt3': dict(name='Chơi chữ, điệp ngữ, liệt kê', isl='TT', area='Biện pháp tu từ', key='', theory=[]),
 'tt4': dict(name='Đảo ngữ, đối ngữ, tương phản, câu hỏi tu từ', isl='TT', area='Biện pháp tu từ', key='', theory=[]),
}

Q = []
def add(t, kind, prompt, tip, **kw):
    Q.append(dict(topic=t, kind=kind, prompt=prompt, tip=tip, xp=10, **kw))
def mcq(t, prompt, opts, tip, text=None, ans=0): add(t,'mcq',prompt,tip,options=opts,answer=ans,text=text)
def tap(t, prompt, text, tokens, correct, tip): add(t,'tap',prompt,tip,text=text,tokens=tokens,correct=correct)
def sort(t, prompt, baskets, items, assign, tip): add(t,'sort',prompt,tip,baskets=baskets,items=items,assign=assign)
def match(t, prompt, pairs, tip): add(t,'match',prompt,tip,left=[a for a,b in pairs],right=[b for a,b in pairs],pairs=list(range(len(pairs))))
def fill(t, prompt, sentence, choices, tip): add(t,'fill',prompt,tip,sentence=sentence,choices=choices,answer=choices[0])
def pair(t, prompt, pairs, opts, tip): add(t,'pair',prompt,tip,pairs=pairs,options=opts,answer=0)
def chat(t, note, prompt, opts, tip): add(t,'chat',prompt,tip,note=note,options=opts,answer=0)
def order(t, prompt, frame, tokens, tip): add(t,'order',prompt,tip,frame=frame,target=tokens)

# ================= ĐẢO 1 =================
T='tn'
tap(T,'Chạm vào trạng ngữ của câu.','Sáng sớm mùa đông, sương phủ trắng cánh đồng.',['Sáng sớm mùa đông','sương','phủ trắng','cánh đồng'],[0],
    '"Sáng sớm mùa đông" đứng đầu câu, ngăn cách bằng dấu phẩy, cho biết thời gian. Đây là trạng ngữ dạng cụm từ.')
mcq(T,'Câu nào có trạng ngữ là một cụm từ?',['Đêm hôm ấy, trời mưa như trút nước.','Đêm, trời mưa như trút nước.','Sáng, mẹ đi chợ.','Trưa, nắng gắt.'],
    '"Đêm hôm ấy" gồm nhiều từ kết hợp, là cụm từ. Ở các câu còn lại, trạng ngữ chỉ là một từ (Đêm, Sáng, Trưa).')
mcq(T,'Trạng ngữ trong câu sau bổ sung thông tin gì?',['Nơi chốn','Thời gian','Nguyên nhân','Mục đích'],
    '"Trên cành bàng trước cửa lớp" cho biết sự việc diễn ra ở đâu, nên là trạng ngữ chỉ nơi chốn.',text='Trên cành bàng trước cửa lớp, đàn chim sẻ ríu rít gọi nhau.')
pair(T,'Trạng ngữ ở câu 2 khác câu 1 thế nào?',['Buổi chiều, chúng em ra sân tập văn nghệ.','Buổi chiều cuối tuần trước, chúng em ra sân tập văn nghệ.'],
    ['Được mở rộng, cho biết thời gian cụ thể hơn','Được rút gọn, câu ngắn hơn','Đổi từ chỉ thời gian sang chỉ nơi chốn','Hai trạng ngữ giống hệt nhau'],
    'Câu 2 thêm "cuối tuần trước" vào trạng ngữ, nên người đọc biết chính xác buổi chiều nào.')
order(T,'Sắp xếp các thẻ để tạo trạng ngữ chỉ thời gian cụ thể.','___, em cùng bố ra vườn tưới cây.',['Sáng','chủ nhật','tuần trước'],
    '"Sáng chủ nhật tuần trước" là cụm từ chỉ thời gian: từ chính "Sáng" đứng đầu, các từ sau bổ sung cho nó.')
fill(T,'Chọn trạng ngữ chỉ THỜI GIAN điền vào chỗ trống.','[...], cả lớp em đi trải nghiệm ở làng gốm.',['Sáng thứ bảy vừa qua','Ở ven sông Thu Bồn','Để tìm hiểu nghề truyền thống','Bằng xe buýt của trường'],
    'Chỉ "Sáng thứ bảy vừa qua" nói về thời gian. Các thẻ còn lại lần lượt chỉ nơi chốn, mục đích, phương tiện.')
sort(T,'Xếp mỗi câu vào giỏ đúng.',['Trạng ngữ là một từ','Trạng ngữ là cụm từ'],
    ['Tối, cả nhà quây quần bên mâm cơm.','Mùa hè năm ngoái, em về quê ngoại.','Trưa, nắng gắt.','Trên con đường làng quen thuộc, bọn trẻ nô đùa.'],[0,1,0,1],
    '"Tối", "Trưa" là một từ. "Mùa hè năm ngoái", "Trên con đường làng quen thuộc" là cụm từ.')
mcq(T,'Mở rộng trạng ngữ bằng cụm từ có tác dụng chính là gì?',['Cung cấp thông tin cụ thể, chi tiết hơn về sự việc','Làm câu ngắn gọn hơn','Biến câu kể thành câu hỏi','Thay thế cho chủ ngữ của câu'],
    'Trạng ngữ dài hơn cho biết rõ hơn thời gian, nơi chốn… của sự việc, giúp câu văn sinh động.')
chat(T,'Bạn Nam viết: "Hôm ấy, em được thầy khen." Cô yêu cầu: chỉ mở rộng TRẠNG NGỮ.','Câu nào làm đúng yêu cầu của cô?',
    ['Hôm ấy, một buổi chiều cuối thu se lạnh, em được thầy khen.','Hôm ấy, em được thầy chủ nhiệm khen trước lớp.','Hôm ấy, em và bạn Lan được thầy khen.','Em được thầy khen.'],
    'Câu 1 thêm thông tin vào trạng ngữ "Hôm ấy". Câu 2 mở rộng vị ngữ, câu 3 mở rộng chủ ngữ, câu 4 bỏ trạng ngữ.')
tap(T,'Chạm vào trạng ngữ của câu.','Giữa sự hồi hộp của cả lớp, cô giáo chậm rãi mở phong bì kết quả.',['Giữa sự hồi hộp của cả lớp','cô giáo','chậm rãi mở','phong bì kết quả'],[0],
    'Trạng ngữ "Giữa sự hồi hộp của cả lớp" là cụm từ, vừa cho biết hoàn cảnh vừa gợi không khí căng thẳng.')
mcq(T,'Trạng ngữ đứng đầu câu sau nêu ý nghĩa gì?',['Mục đích','Thời gian','Nơi chốn','Phương tiện'],
    '"Để chuẩn bị cho hội trại" trả lời câu hỏi "Để làm gì?", nên là trạng ngữ chỉ mục đích.',text='Để chuẩn bị cho hội trại, lớp em tập dượt suốt tuần.')
match(T,'Nối mỗi trạng ngữ với ý nghĩa của nó.',[('Sáng sớm tinh mơ','Thời gian'),('Dưới gốc phượng già','Nơi chốn'),('Nhờ sự giúp đỡ của các bạn','Nguyên nhân'),('Bằng đôi bàn tay khéo léo','Phương tiện')],
    'Thời gian: khi nào? Nơi chốn: ở đâu? Nguyên nhân: vì sao, nhờ đâu? Phương tiện: bằng gì?')
mcq(T,'Câu nào mở rộng trạng ngữ của câu "Đêm, gió thổi mạnh." để gợi không khí mùa đông?',['Đêm cuối tháng Chạp lạnh giá, gió thổi mạnh.','Đêm, gió thổi mạnh làm cửa sổ rung lên.','Đêm, gió mùa hè thổi mạnh.','Gió thổi mạnh.'],
    'Chỉ câu 1 thêm thông tin vào trạng ngữ "Đêm", và "cuối tháng Chạp lạnh giá" gợi đúng không khí mùa đông.')
order(T,'Sắp xếp các thẻ để tạo trạng ngữ chỉ nơi chốn.','___, ông em ngồi đọc báo.',['Trên','chiếc ghế đá','cạnh','hồ sen'],
    '"Trên chiếc ghế đá cạnh hồ sen" là cụm từ chỉ nơi chốn, chi tiết hơn nhiều so với "Trên ghế".')

T='tl'
tap(T,'Chạm vào TẤT CẢ các từ láy.','Tiếng suối chảy róc rách, đàn chim hót líu lo trên những tán cây.',['Tiếng suối','chảy','róc rách','đàn chim','líu lo','tán cây'],[2,4],
    '"Róc rách", "líu lo" có các tiếng lặp vần, mô phỏng âm thanh của suối và tiếng chim.')
sort(T,'Xếp các từ vào giỏ đúng.',['Từ láy','Từ ghép'],['lấp lánh','nhà cửa','rì rào','bàn ghế','thăm thẳm','xe đạp'],[0,1,0,1,0,1],
    'Từ láy có các tiếng lặp âm/vần (lấp lánh, rì rào, thăm thẳm). Từ ghép gồm các tiếng có nghĩa ghép lại (nhà cửa, bàn ghế, xe đạp).')
sort(T,'Xếp các từ láy vào đúng loại.',['Láy toàn bộ','Láy bộ phận'],['xanh xanh','nho nhỏ','lấp ló','lao xao','đo đỏ','bồn chồn'],[0,0,1,1,0,1],
    'Láy toàn bộ lặp cả tiếng, có thể đổi thanh (nho nhỏ, đo đỏ). Láy bộ phận chỉ lặp âm đầu (lấp ló) hoặc vần (lao xao, bồn chồn).')
mcq(T,'Từ láy "lon ton" trong câu sau gợi tả điều gì?',['Dáng đi nhanh nhẹn, bước ngắn của con vật nhỏ','Tiếng kêu to và vang','Dáng đi chậm chạp, nặng nề','Màu lông của mèo con'],
    '"Lon ton" gợi dáng đi, chạy nhanh với những bước ngắn, thường dùng cho trẻ nhỏ hoặc con vật nhỏ.',text='Chú mèo con lon ton chạy theo mẹ.')
mcq(T,'Từ láy nào mô phỏng âm thanh?',['rì rào','lấp lánh','thăm thẳm','mênh mông'],
    '"Rì rào" mô phỏng tiếng sóng, tiếng gió, tiếng lá. Các từ khác gợi ánh sáng (lấp lánh), độ sâu (thăm thẳm), độ rộng (mênh mông).')
fill(T,'Chọn từ láy phù hợp.','Đêm trăng, mặt hồ [...] những ánh vàng.',['lấp lánh','róc rách','lom khom','thoăn thoắt'],
    '"Lấp lánh" gợi ánh sáng phản chiếu lúc ẩn lúc hiện, hợp với ánh trăng trên mặt hồ.')
fill(T,'Chọn từ láy phù hợp.','Đôi tay mẹ [...] gói từng chiếc bánh chưng.',['thoăn thoắt','lấp lánh','rì rào','thăm thẳm'],
    '"Thoăn thoắt" gợi động tác nhanh, nhịp nhàng, khéo léo của đôi tay.')
pair(T,'Từ láy "lăn tăn" ở câu 2 có tác dụng gì?',['Những con sóng nhỏ vỗ vào bờ cát.','Những con sóng lăn tăn vỗ vào bờ cát.'],
    ['Gợi hình ảnh gợn sóng nhỏ, đều, nối tiếp nhau','Cho biết thời gian sóng vỗ','Làm câu ngắn gọn hơn','Cho biết số lượng con sóng'],
    'Nhờ từ láy "lăn tăn", người đọc hình dung rõ những gợn sóng nhỏ, li ti, nối tiếp nhau.')
match(T,'Nối từ láy với điều nó gợi tả.',[('lom khom','Dáng người cúi xuống'),('thánh thót','Âm thanh trong, rơi từng tiếng'),('ngào ngạt','Mùi hương lan toả mạnh'),('chót vót','Độ cao vượt hẳn lên')],
    'Mỗi từ láy gợi một nét riêng: hình dáng, âm thanh, mùi hương, độ cao.')
chat(T,'Bạn Mai tả cơn mưa: "Mưa rơi trên mái tôn." Bạn muốn câu văn gợi được âm thanh.','Em khuyên Mai sửa thành câu nào?',
    ['Mưa rơi lộp độp trên mái tôn.','Mưa rơi nhiều trên mái tôn.','Mưa rơi trên mái tôn cũ.','Mưa rơi mênh mông trên mái tôn.'],
    '"Lộp độp" là từ láy mô phỏng tiếng mưa rơi trên mái tôn. "Mênh mông" cũng là từ láy nhưng gợi không gian, không gợi âm thanh.')
mcq(T,'Từ nào KHÔNG phải từ láy?',['nhà cửa','long lanh','xinh xắn','ríu rít'],
    '"Nhà cửa" là từ ghép (hai tiếng đều có nghĩa). "Long lanh", "xinh xắn", "ríu rít" là từ láy.')
tap(T,'Chạm vào TẤT CẢ các từ láy trong hai câu thơ.','Lom khom dưới núi, tiều vài chú\nLác đác bên sông, chợ mấy nhà.\n(Bà Huyện Thanh Quan, Qua Đèo Ngang)',['Lom khom','dưới núi','tiều vài chú','Lác đác','bên sông','chợ mấy nhà'],[0,3],
    '"Lom khom" (dáng người cúi) và "lác đác" (thưa thớt, rải rác) là từ láy, gợi cảnh vắng vẻ ở Đèo Ngang.')
mcq(T,'Từ láy "lác đác" trong câu thơ trên gợi tả điều gì?',['Cảnh chợ thưa thớt, rải rác, vắng vẻ','Cảnh chợ đông đúc, nhộn nhịp','Âm thanh ồn ào nơi bến sông','Màu sắc tươi sáng của cảnh vật'],
    '"Lác đác" nghĩa là thưa thớt, mỗi chỗ một ít. Nhà thơ dùng từ này để gợi cảnh hoang vắng.',text='Lác đác bên sông, chợ mấy nhà.')
mcq(T,'Tác dụng chung của từ láy trong thơ văn là gì?',['Gợi hình ảnh, âm thanh, cảm xúc sinh động, tăng sức biểu cảm','Làm câu văn ngắn gọn hơn','Giúp xác định thời gian của sự việc','Nối các câu trong đoạn văn với nhau'],
    'Từ láy giàu sức gợi: gợi hình dáng, âm thanh, màu sắc, cảm xúc.')

T='tc'
tap(T,'Chạm vào CHỦ NGỮ của câu.','Những chú chim sẻ nhỏ bé đang tắm nắng trên mái ngói.',['Những chú chim sẻ nhỏ bé','đang tắm nắng','trên mái ngói'],[0],
    'Chủ ngữ trả lời câu hỏi "Con gì?": "Những chú chim sẻ nhỏ bé", là cụm từ đã được mở rộng.')
tap(T,'Chạm vào TẤT CẢ các phần thuộc VỊ NGỮ.','Đàn trâu thong thả gặm cỏ bên bờ đê.',['Đàn trâu','thong thả','gặm cỏ','bên bờ đê'],[1,2,3],
    'Vị ngữ trả lời "Làm gì?": "thong thả gặm cỏ bên bờ đê", là cụm từ có động từ "gặm" làm trung tâm.')
mcq(T,'Câu nào có chủ ngữ được mở rộng bằng cụm từ?',['Một đàn cò trắng chao liệng trên đồng.','Cò bay.','Ong bay.','Gió thổi.'],
    '"Một đàn cò trắng" cho biết thêm số lượng và màu sắc. Ở các câu khác, chủ ngữ chỉ là một từ.')
pair(T,'Câu 2 đã mở rộng thành phần nào so với câu 1?',['Gió thổi.','Gió thổi lồng lộng qua cánh đồng.'],['Vị ngữ','Chủ ngữ','Trạng ngữ','Cả chủ ngữ và vị ngữ'],
    'Chủ ngữ "Gió" giữ nguyên. Vị ngữ "thổi" được mở rộng thành "thổi lồng lộng qua cánh đồng".')
pair(T,'Câu 2 đã mở rộng thành phần nào so với câu 1?',['Hoa nở.','Những chùm hoa phượng đầu hạ đã nở đỏ rực sân trường.'],['Cả chủ ngữ và vị ngữ','Chỉ chủ ngữ','Chỉ vị ngữ','Trạng ngữ'],
    'Chủ ngữ "Hoa" → "Những chùm hoa phượng đầu hạ"; vị ngữ "nở" → "đã nở đỏ rực sân trường".')
order(T,'Sắp xếp các thẻ để mở rộng chủ ngữ "Ong".','___ bay đi tìm mật.',['Mấy','chú ong vàng','chăm chỉ'],
    '"Mấy chú ong vàng chăm chỉ" cho biết số lượng, màu sắc và đức tính của những chú ong.')
order(T,'Sắp xếp các thẻ để mở rộng vị ngữ.','Không khí ___.',['trong lành','và mát rượi','sau cơn mưa'],
    '"trong lành và mát rượi sau cơn mưa" là vị ngữ được mở rộng, nêu đặc điểm và hoàn cảnh.')
mcq(T,'Rút gọn chủ ngữ "Một tiếng chim lạ" thành "Tiếng chim" thì câu mất đi thông tin gì?',['Số lượng và đặc điểm "lạ" của tiếng chim','Thời gian','Nơi chốn','Không mất thông tin nào'],
    'Cụm từ "Một tiếng chim lạ" cho biết chỉ có một tiếng và đó là tiếng chim lạ, gây chú ý.',text='Một tiếng chim lạ cất lên giữa rừng chiều.')
fill(T,'Chọn cụm từ làm VỊ NGỮ phù hợp.','Dòng sông quê em [...].',['uốn lượn mềm mại như dải lụa','những chiếc thuyền nan','vào mùa nước nổi','của tuổi thơ em'],
    'Vị ngữ cần nêu đặc điểm, hoạt động của "dòng sông": "uốn lượn mềm mại như dải lụa".')
sort(T,'Xếp mỗi câu vào giỏ đúng.',['Chủ ngữ là một từ','Chủ ngữ là cụm từ'],['Mẹ đi làm.','Cô giáo chủ nhiệm lớp em rất hiền.','Trời hửng nắng.','Những hạt mưa đầu mùa rơi lộp độp.'],[0,1,0,1],
    '"Mẹ", "Trời" là một từ. "Cô giáo chủ nhiệm lớp em", "Những hạt mưa đầu mùa" là cụm từ.')
mcq(T,'Vì sao khi miêu tả, nhà văn hay mở rộng chủ ngữ, vị ngữ bằng cụm từ?',['Để sự vật, hoạt động hiện lên cụ thể, sinh động hơn','Để câu văn ngắn hơn','Để khỏi phải dùng trạng ngữ','Vì câu chỉ có một từ là sai ngữ pháp'],
    'Cụm từ chứa thêm thông tin về số lượng, đặc điểm, cách thức nên hình ảnh rõ nét hơn. Câu "Gió thổi." vẫn đúng ngữ pháp.')
chat(T,'Bạn Hoa viết: "Con mèo ngủ." Cô yêu cầu: mở rộng CẢ chủ ngữ và vị ngữ.','Câu nào đúng yêu cầu?',
    ['Con mèo mướp nhà em đang ngủ say trên bậu cửa.','Con mèo mướp nhà em ngủ.','Con mèo ngủ say trên bậu cửa.','Buổi trưa, con mèo ngủ.'],
    'Câu 1 mở rộng cả chủ ngữ (con mèo mướp nhà em) và vị ngữ (đang ngủ say trên bậu cửa).')
mcq(T,'Vị ngữ của câu sau là gì?',['trong xanh quá','Bầu trời mùa thu','mùa thu','quá'],
    'Chủ ngữ là "Bầu trời mùa thu"; vị ngữ "trong xanh quá" nêu đặc điểm của bầu trời.',text='Bầu trời mùa thu trong xanh quá.')
mcq(T,'Câu nào có VỊ NGỮ được mở rộng bằng cụm từ?',['Mặt trời từ từ nhô lên sau rặng tre.','Mặt trời mọc.','Chim hót.','Lá rơi.'],
    'Vị ngữ "từ từ nhô lên sau rặng tre" là cụm từ, cho biết cách thức và nơi chốn của hoạt động.')

# ================= ĐẢO 2 =================
T='ngt'
tap(T,'Chạm vào cụm từ dùng cách nói giảm nói tránh.','Ông ấy đã đi xa mãi mãi, để lại bao nỗi nhớ thương.',['Ông ấy','đã đi xa mãi mãi','để lại','bao nỗi nhớ thương'],[1],
    '"Đã đi xa mãi mãi" thay cho "đã chết", giảm bớt cảm giác đau buồn.')
mcq(T,'Câu sau nói giảm nói tránh bằng cách nào?',['Phủ định từ trái nghĩa ("chưa hay" thay cho "dở")','Dùng từ Hán Việt đồng nghĩa','Phóng đại sự việc','So sánh với sự vật khác'],
    '"Chưa hay lắm" là phủ định của "hay" để thay cho từ "dở", nghe nhẹ nhàng, tế nhị hơn.',text='Bài văn của em còn chưa hay lắm.')
sort(T,'Xếp mỗi câu vào giỏ đúng.',['Có nói giảm nói tránh','Không có'],['Cụ đã quy tiên.','Cụ đã chết.','Bạn ấy học chưa tốt lắm.','Bạn ấy học kém.'],[0,1,0,1],
    '"Quy tiên", "chưa tốt lắm" là cách nói tế nhị; "chết", "kém" là cách nói thẳng.')
match(T,'Nối cách nói thẳng với cách nói giảm nói tránh tương ứng.',[('chết','từ trần'),('già','có tuổi'),('mù','khiếm thị'),('đuổi việc','cho nghỉ việc')],
    'Các từ bên phải nghe nhẹ nhàng, lịch sự hơn mà vẫn giữ nguyên ý.')
fill(T,'Chọn cách nói tế nhị.','Bác ấy bị [...] nên phải dùng máy trợ thính.',['khiếm thính','khiếm thị','điếc đặc','mất hết'],
    '"Khiếm thính" là cách nói lịch sự thay cho "điếc". "Khiếm thị" là nói về mắt.')
mcq(T,'Mục đích chính của nói giảm nói tránh là gì?',['Tránh gây đau buồn, nặng nề; giữ phép lịch sự','Phóng đại sự việc để gây cười','Lặp lại từ ngữ để nhấn mạnh','Làm cho đồ vật có hồn như con người'],
    'Phóng đại là nói quá, lặp từ là điệp ngữ, làm vật có hồn là nhân hoá.')
chat(T,'Em muốn góp ý bài thuyết trình của bạn: hơi dài và khó theo dõi.','Câu nào tế nhị nhất?',
    ['Bài của bạn nội dung hay, nếu gọn hơn một chút thì mọi người sẽ dễ theo dõi hơn.','Bài của bạn dài lê thê, chẳng ai hiểu gì.','Bạn nói kém quá.','Thôi bạn đừng thuyết trình nữa.'],
    'Câu 1 ghi nhận điểm tốt và góp ý bằng cách nói vòng, giữ được tình cảm bạn bè.')
pair(T,'Vì sao câu 1 phù hợp hơn khi nói về người lính?',['Anh ấy đã hi sinh khi làm nhiệm vụ.','Anh ấy đã chết khi làm nhiệm vụ.'],
    ['"Hi sinh" trang trọng, giảm đau thương và thể hiện sự trân trọng','Vì câu 1 ngắn hơn','Vì "hi sinh" là từ láy','Vì câu 2 sai ngữ pháp'],
    '"Hi sinh" là cách nói giảm nói tránh trang trọng, bày tỏ lòng biết ơn với người đã ngã xuống.')
mcq(T,'Trường hợp nào KHÔNG nên dùng nói giảm nói tránh?',['Khi cần cảnh báo nguy hiểm rõ ràng: "Coi chừng điện giật!"','Khi báo tin buồn cho gia đình','Khi góp ý khuyết điểm của bạn','Khi nói về người khuyết tật'],
    'Khi cần cảnh báo hoặc thông tin cần chính xác, phải nói thẳng để người nghe hiểu ngay.')
tap(T,'Chạm vào cụm từ nói giảm nói tránh.','Bác Dương thôi đã thôi rồi,\nNước mây man mác ngậm ngùi lòng ta.\n(Nguyễn Khuyến, Khóc Dương Khuê)',['Bác Dương','thôi đã thôi rồi','Nước mây','man mác','ngậm ngùi lòng ta'],[1],
    '"Thôi đã thôi rồi" nói về sự ra đi của người bạn mà không dùng từ "chết", nhẹ nhàng mà thấm thía.')
mcq(T,'Câu nào dùng cách NÓI VÒNG để góp ý "Con làm bài kiểm tra kém lắm"?',['Lần sau con cần cố gắng hơn nữa nhé.','Con làm bài kém lắm.','Con làm bài tệ quá.','Con làm bài rất giỏi.'],
    'Nói vòng: không nói thẳng "kém" mà hướng tới điều cần làm, người nghe dễ tiếp nhận.')
fill(T,'Chọn từ ngữ phù hợp, thể hiện sự tôn trọng.','Ông nội bạn Minh mới [...] tuần trước, cả lớp đến viếng.',['qua đời','tắt thở','bỏ đi','đi chơi'],
    '"Qua đời" là cách nói giảm nói tránh lịch sự khi nói về người đã mất.')
mcq(T,'Câu "Cụ ấy đã quy tiên." nói giảm nói tránh bằng cách nào?',['Dùng từ Hán Việt đồng nghĩa','Nói vòng','Phủ định từ trái nghĩa','Nói quá'],
    '"Quy tiên" là từ Hán Việt đồng nghĩa với "chết", mang sắc thái trang trọng.')
sort(T,'Xếp mỗi câu vào đúng cách nói giảm nói tránh.',['Từ Hán Việt đồng nghĩa','Phủ định từ trái nghĩa','Nói vòng'],
    ['Bà cụ đã tạ thế.','Bức tranh này chưa đẹp lắm.','Bạn ấy không được cao lắm.','Em ấy cần chú ý hơn đến chữ viết.'],[0,1,1,2],
    '"Tạ thế" là từ Hán Việt; "chưa đẹp", "không cao" là phủ định từ trái nghĩa; câu cuối nói vòng thay cho "chữ xấu".')

T='bt'
mcq(T,'Hai câu ca dao sau dùng biện pháp tu từ nào?',['Nhân hoá','So sánh','Điệp ngữ','Nói giảm nói tránh'],
    'Người nông dân gọi "trâu ơi", trò chuyện với trâu như với người bạn. Đó là nhân hoá.',text='Trâu ơi, ta bảo trâu này,\nTrâu ra ngoài ruộng, trâu cày với ta.\n(Ca dao)')
tap(T,'Chạm vào TẤT CẢ các từ so sánh.','Công cha như núi Thái Sơn,\nNghĩa mẹ như nước trong nguồn chảy ra.\n(Ca dao)',['Công cha','như','núi Thái Sơn','Nghĩa mẹ','như','nước trong nguồn'],[1,4],
    'Từ "như" nối vế được so sánh (công cha, nghĩa mẹ) với vế dùng để so sánh (núi Thái Sơn, nước trong nguồn).')
mcq(T,'Câu "Học, học nữa, học mãi." dùng biện pháp tu từ nào?',['Điệp ngữ','So sánh','Nhân hoá','Nói giảm nói tránh'],
    'Từ "học" được lặp lại ba lần để nhấn mạnh việc học suốt đời.')
sort(T,'Xếp mỗi câu vào giỏ biện pháp tu từ đúng.',['So sánh','Nhân hoá','Điệp ngữ'],
    ['Chiếc lá vàng rơi xuống như cánh bướm chao nghiêng.','Bác chổi tre cần mẫn quét sạch sân.','Nhớ sao tiếng mẹ ru, nhớ sao bát canh cua.','Chị gió đùa nghịch với mái tóc em.'],[0,1,2,1],
    'Có "như": so sánh. Gọi "bác chổi", "chị gió" và tả như người: nhân hoá. Lặp "nhớ sao": điệp ngữ.')
fill(T,'Hoàn thành phép so sánh.','Trăng tròn [...] cái đĩa bạc treo giữa trời.',['như','và','nhưng','của'],
    '"Như" là từ so sánh, nối "trăng tròn" với "cái đĩa bạc".')
mcq(T,'Tác dụng của điệp ngữ là gì?',['Nhấn mạnh ý, tạo nhịp điệu, tăng sức biểu cảm','Làm sự vật có hồn như người','Tránh gây cảm giác đau buồn','Cho biết thời gian của sự việc'],
    'Làm sự vật có hồn là nhân hoá; tránh đau buồn là nói giảm nói tránh.')
match(T,'Nối mỗi câu với biện pháp tu từ được dùng.',[('Mây trắng trôi lững lờ như đàn cừu.','So sánh'),('Cô chim sâu chăm chỉ bắt sâu cho vườn.','Nhân hoá'),('Mẹ ơi, mẹ ơi, con nhớ mẹ nhiều!','Điệp ngữ'),('Cụ già đã từ trần hôm qua.','Nói giảm nói tránh')],
    'Dấu hiệu: "như" (so sánh); gọi "cô chim sâu" (nhân hoá); lặp "mẹ ơi" (điệp ngữ); "từ trần" (nói giảm nói tránh).')
chat(T,'Bạn Tuấn viết: "Mặt trời mọc." Bạn muốn dùng phép NHÂN HOÁ.','Câu nào đúng yêu cầu?',
    ['Ông mặt trời thức dậy, vươn vai chào ngày mới.','Mặt trời đỏ như quả cầu lửa.','Mặt trời mọc lúc sáu giờ.','Mặt trời mọc trên biển.'],
    'Gọi "ông mặt trời", tả "thức dậy, vươn vai" như người là nhân hoá. Câu 2 là so sánh.')
mcq(T,'Trong câu ca dao, sự vật được dùng để so sánh là gì?',['tấm lụa đào','thân em','như','giữa chợ'],
    '"Thân em" là sự vật được so sánh; "tấm lụa đào" là sự vật dùng để so sánh; "như" là từ so sánh.',text='Thân em như tấm lụa đào,\nPhất phơ giữa chợ biết vào tay ai.\n(Ca dao)')
tap(T,'Chạm vào TẤT CẢ các từ được lặp lại (điệp ngữ).','Em yêu biển, yêu cánh buồm nâu, yêu cả tiếng sóng rì rào.',['Em','yêu','biển','yêu','cánh buồm nâu','yêu','tiếng sóng rì rào'],[1,3,5],
    'Từ "yêu" lặp lại ba lần, nhấn mạnh tình cảm của em với biển.')
mcq(T,'Câu nào KHÔNG dùng phép nhân hoá?',['Con mèo nằm sưởi nắng trên hiên.','Chú gà trống gáy vang gọi cả xóm dậy.','Cây bàng già đứng trầm ngâm bên cổng trường.','Dòng sông mải miết hát suốt ngày đêm.'],
    'Mèo nằm sưởi nắng là hoạt động thật của mèo. Các câu còn lại gọi, tả vật bằng từ ngữ dành cho người.')
mcq(T,'Câu nào là so sánh KHÔNG ngang bằng?',['Con hơn cha là nhà có phúc.','Trẻ em như búp trên cành.','Mặt hồ phẳng lặng như tấm gương.','Nước trong như ngọc.'],
    'Từ "hơn" cho thấy hai đối tượng không ngang bằng. "Như" là so sánh ngang bằng.')
mcq(T,'Tác dụng của phép nhân hoá là gì?',['Làm sự vật gần gũi, sinh động, có tâm hồn như con người','Phóng đại sự việc','Giảm nhẹ nỗi đau','Liệt kê nhiều sự vật'],
    'Nhân hoá giúp thế giới loài vật, cây cối, đồ vật trở nên gần gũi với con người.')
fill(T,'Điền từ ngữ để tạo điệp ngữ nhấn mạnh tình yêu quê hương.','Quê em có luỹ tre xanh, quê em có dòng sông hiền, [...] có những con người chân chất.',['quê em','thành phố','ngày xưa','bởi vì'],
    'Lặp lại "quê em" tạo nhịp điệu và nhấn mạnh niềm tự hào về quê hương.')

T='ng'
mcq(T,'Từ "xuân" trong "tuổi xuân" có nghĩa là gì?',['Tuổi trẻ, thời tươi đẹp của đời người','Mùa đầu tiên trong năm','Một năm','Cây cối đâm chồi'],
    'Trong "tuổi xuân", "xuân" dùng theo nghĩa chuyển, chỉ tuổi trẻ.')
match(T,'Nối mỗi cách dùng từ "chân" với nghĩa của nó.',[('chân bàn','Bộ phận dưới cùng đỡ đồ vật'),('chân núi','Phần dưới cùng của núi'),('đau chân','Bộ phận cơ thể dùng để đi'),('chân sút','Cầu thủ giỏi sút bóng')],
    '"Chân" trong "đau chân" là nghĩa gốc; các cách dùng còn lại là nghĩa chuyển.')
sort(T,'Từ "ngọt" trong mỗi câu dùng theo nghĩa nào?',['Nghĩa gốc (vị ngọt)','Nghĩa chuyển'],['Quả xoài này ngọt lịm.','Cô ấy có giọng nói ngọt.','Chè đỗ đen rất ngọt.','Con dao này cắt ngọt lắm.'],[0,1,0,1],
    'Nghĩa gốc: vị như đường. Nghĩa chuyển: giọng nói dễ nghe; dao cắt dễ, êm.')
mcq(T,'Từ "đầu" trong "đầu làng" dùng theo nghĩa nào?',['Nghĩa chuyển: phần phía trước nhất của làng','Nghĩa gốc: bộ phận trên cùng của cơ thể','Nghĩa chuyển: người đứng đầu','Nghĩa gốc: phần tóc'],
    '"Đầu làng" là phần ngoài cùng, phía trước của làng, nghĩa chuyển từ "đầu" của cơ thể.')
mcq(T,'Trong câu sau, từ "ăn" có nghĩa là gì?',['Tiêu tốn nhiều nhiên liệu','Đưa thức ăn vào miệng','Giành phần thắng','Thấm, ngấm vào'],
    '"Xe ăn xăng" là nghĩa chuyển: xe tiêu tốn xăng.',text='Chiếc xe máy cũ này ăn xăng quá.')
pair(T,'Từ "thơm" ở câu 2 có nghĩa là gì?',['Hoa nhài thơm ngát.','Tiếng thơm của bác vang khắp vùng.'],
    ['Tốt đẹp, được mọi người khen ngợi','Có mùi dễ chịu','Ngon miệng','Sạch sẽ'],
    '"Tiếng thơm" là danh tiếng tốt, nghĩa chuyển của "thơm" (mùi dễ chịu).')
mcq(T,'Muốn hiểu đúng nghĩa của một từ nhiều nghĩa, em cần dựa vào đâu?',['Ngữ cảnh: các từ đi kèm, câu và đoạn chứa từ đó','Số tiếng của từ','Chữ cái đầu của từ','Vị trí của từ trong từ điển'],
    'Cùng một từ có thể mang nghĩa khác nhau trong những ngữ cảnh khác nhau.')
tap(T,'Chạm vào từ được dùng theo nghĩa chuyển.','Mùa xuân là Tết trồng cây,\nLàm cho đất nước càng ngày càng xuân.\n(Hồ Chí Minh)',['Mùa xuân','là Tết trồng cây','Làm cho','đất nước','càng ngày càng','xuân'],[5],
    'Chữ "xuân" ở cuối câu có nghĩa là tươi đẹp, tràn đầy sức sống. "Mùa xuân" ở đầu câu là nghĩa gốc.')
mcq(T,'"Mùi vị" trong "mùi vị quê hương" khác "mùi vị trái chín" ở điểm nào?',['Mang nghĩa chuyển: những cảm nhận, kỉ niệm riêng về quê hương','Chỉ mùi và vị của món ăn quê','Hai cách dùng giống hệt nhau','Chỉ cảm giác cay đắng'],
    '"Mùi vị trái chín" là nghĩa gốc (mùi và vị cảm nhận bằng mũi, lưỡi). "Mùi vị quê hương" gợi những gì thân thuộc của quê.')
match(T,'Nối mỗi cách dùng từ "mũi" với nghĩa của nó.',[('mũi thuyền','Phần nhọn phía trước thuyền'),('mũi kim','Đầu nhọn của kim'),('sổ mũi','Bộ phận cơ thể dùng để thở'),('mũi Cà Mau','Phần đất nhô ra biển')],
    '"Sổ mũi" dùng nghĩa gốc; các cách còn lại là nghĩa chuyển dựa trên hình dáng nhọn, nhô ra.')
fill(T,'Chọn nghĩa đúng của từ "cây" trong câu.','"Anh ấy là một cây văn nghệ của lớp." – "cây" ở đây chỉ [...].',['người giỏi, nổi bật về một mặt','thực vật có thân, lá','đơn vị đo chiều dài','đồ dùng bằng gỗ'],
    '"Cây văn nghệ" là người hát hay, múa giỏi, nghĩa chuyển của "cây".')
sort(T,'Từ "lá" trong mỗi câu dùng theo nghĩa nào?',['Nghĩa gốc','Nghĩa chuyển'],['Lá bàng đỏ rực.','Em viết lá thư gửi bà.','Cây chuối có lá to.','Lá cờ tung bay trước gió.'],[0,1,0,1],
    '"Lá" của cây là nghĩa gốc; "lá thư", "lá cờ" là nghĩa chuyển, dựa trên hình dáng mỏng, dẹt.')
mcq(T,'Nhan đề bài thơ "Gặp lá cơm nếp" (Thanh Thảo) dùng từ "gặp" có gì đặc biệt?',['Từ thường dùng cho người; đặt với "lá" khiến chiếc lá như người thân lâu ngày gặp lại','Dùng sai từ','Chỉ việc nhìn thấy lá trên cây','Có nghĩa là hái lá'],
    '"Gặp" thường nói về người với người. Dùng "gặp" với lá cơm nếp gợi niềm xúc động như gặp lại mẹ, gặp lại quê.')
chat(T,'Em gái hỏi: "Sao người ta nói đồng hồ \'chạy\'? Đồng hồ đâu có chân!"','Em giải thích "chạy" ở đây nghĩa là gì?',
    ['Hoạt động, vận hành (máy móc)','Di chuyển nhanh bằng chân','Trốn tránh','Lo liệu công việc'],
    '"Đồng hồ chạy" dùng nghĩa chuyển: máy móc đang hoạt động. Nghĩa gốc là di chuyển nhanh bằng chân.')

import os
HERE=os.path.dirname(os.path.abspath(__file__))
for _f in ['more_d1.py','more_d2.py','more_d3.py','more_d4.py','more_de.py','more_bank.py','more_ontap.py']: exec(open(os.path.join(HERE,_f),encoding='utf-8').read())

# ================= ĐẢO TU TỪ (ngân hàng cũ) =================
old = json.load(open('/home/claude/build/data.json'))['questions']
secmap = {'SEC_01':'tt1','SEC_02':'tt2','SEC_03':'tt3','SEC_04':'tt4'}
ORD = lambda q: 0 if q['lesson']=='Ôn tập' else int(re.search(r'\d', q['lesson']).group())
old.sort(key=lambda q:(q['sec'], ORD(q), q['unit']))
for q in old:
    o = {k:v for k,v in q.items() if k not in ('unit','sec','bp','lesson','level','src','id')}
    o['topic'] = secmap[q['sec']]; o['tag'] = q['bp']
    Q.append(o)

# id + tag + đảo
cnt = {}
for q in Q:
    t = q['topic']; cnt[t] = cnt.get(t,0)+1
    q['id'] = f"{t}_{cnt[t]:02d}"
    q.setdefault('tag', TOPICS[t]['name'])
    q['isl'] = TOPICS[t]['isl']
    if TOPICS[t].get('ps'): q['ps'] = TOPICS[t]['ps']

# ================= LINH THẺ =================
# r: 1 thường, 2 hiếm, 3 huyền thoại (nhân vật đồng hành)
# Linh thẻ: con vật và linh vật may mắn của từng đảo. Thẻ Huyền thoại (r=3) là bạn đồng hành của đảo.
CARDS = [
 dict(id='c_hoai', isl='D1', r=1, icon='bee', name='Ong mật U Minh', src='Gợi từ "Đi lấy mật" – Đoàn Giỏi', d='Đàn ong rừng U Minh siêng năng làm mật. Ong chỉ đốt khi tổ bị phá, nên người "ăn ong" phải hiểu tập tính của chúng.'),
 dict(id='c_bongchanh', isl='D1', r=2, icon='bird', name='Đại bàng Bầu Trời', src='Linh vật Đảo 1', d='Sải cánh trên bầu trời tuổi thơ, nhắc em luôn mơ ước bay cao, bay xa.'),
 dict(id='c_an', isl='D1', r=1, icon='otter', name='Rái cá rừng tràm', src='Gợi từ "Đi lấy mật" – Đoàn Giỏi', d='Chú rái cá tinh nghịch sống bên những con kênh ở rừng tràm phương Nam.'),
 dict(id='c_co', isl='D1', r=1, icon='monkey', name='Khỉ con lém lỉnh', src='Linh vật Đảo 1', d='Leo trèo giỏi, hay tò mò khám phá như những đứa trẻ trong các trang văn tuổi thơ.'),
 dict(id='c_tianuoi', isl='D1', r=3, icon='dragon', name='Rồng con Tuổi Thơ', src='Bạn đồng hành Đảo 1', d='Rồng là linh vật đứng đầu tứ linh, tượng trưng cho sức mạnh và may mắn. Rồng con đồng hành cùng em trên Đảo 1.'),
 dict(id='c_linh', isl='D2', r=2, icon='elephant', name='Voi con mê đồng dao', src='Gợi từ "Đồng dao mùa xuân"', d='Voi con thích nghe những câu đồng dao, vừa nghe vừa vẫy tai theo nhịp.'),
 dict(id='c_lacomnep', isl='D2', r=1, icon='pig', name='Heo đất may mắn', src='Linh vật Đảo 2', d='Heo đất giữ từng đồng tiết kiệm. Ở quê, heo đất là món quà mong ước đủ đầy.'),
 dict(id='c_gio', isl='D2', r=1, icon='rabbit', name='Thỏ con đón gió', src='Gợi từ "Trở gió" – Nguyễn Ngọc Tư', d='Thỏ con vểnh tai nghe cơn gió trở mùa, đoán xem gió mang theo điều gì.'),
 dict(id='c_concon', isl='D2', r=3, icon='lion', name='Lân may mắn', src='Bạn đồng hành Đảo 2', d='Lân là một trong tứ linh. Múa lân ngày Tết để cầu may, xua điều xấu. Lân đồng hành cùng em trên Đảo 2.'),
 dict(id='c_duysen', isl='D3', r=2, icon='bear', name='Gấu nâu hiền lành', src='Linh vật Đảo 3', d='To khoẻ mà hiền, luôn che chở bạn nhỏ, như người thầy che chở học trò.'),
 dict(id='c_cauBe3', isl='D3', r=1, icon='cat', name='Mèo mướp', src='Gợi từ "Vừa nhắm mắt vừa mở cửa sổ"', d='Nhắm mắt vẫn biết khu vườn có gì nhờ đôi tai thính và chiếc mũi nhạy.'),
 dict(id='c_antunai', isl='D3', r=1, icon='dog', name='Cún con trung thành', src='Linh vật Đảo 3', d='Cún con luôn quấn quýt bên người thân, biểu tượng của tình nghĩa.'),
 dict(id='c_thuyen', isl='D3', r=1, icon='dolphin', name='Cá heo làng chài', src='Gợi từ "Quê hương" – Tế Hanh', d='Cá heo bơi theo thuyền ra khơi, vui đùa giữa sóng biển quê hương.'),
 dict(id='c_bo', isl='D3', r=3, icon='turtle', name='Rùa thần', src='Bạn đồng hành Đảo 3', d='Rùa (quy) là một trong tứ linh, tượng trưng cho sự bền bỉ và trường thọ. Rùa thần đồng hành cùng em trên Đảo 3.'),
 dict(id='c_chienchien', isl='D4', r=1, icon='chick', name='Gà con vàng', src='Linh vật Đảo 4', d='Gà con lon ton đón nắng xuân, kêu "chiếp chiếp" vang cả sân.'),
 dict(id='c_hoatim', isl='D4', r=1, icon='butterfly', name='Bướm xanh mùa xuân', src='Gợi từ "Mùa xuân nho nhỏ" – Thanh Hải', d='Bướm bay lượn bên bông hoa tím biếc giữa dòng sông xanh.'),
 dict(id='c_aocham', isl='D4', r=2, icon='deer', name='Hươu sao vùng núi', src='Gợi từ "Đường núi" – Nguyễn Đình Thi', d='Hươu sao nhanh nhẹn, nhảy qua những nương rẫy vùng cao.'),
 dict(id='c_cogome', isl='D4', r=3, icon='koi', name='Cá chép đỏ', src='Bạn đồng hành Đảo 4', d='Cá chép vượt vũ môn hoá rồng: biểu tượng của sự kiên trì và học hành đỗ đạt. Cá chép đồng hành cùng em trên Đảo 4.'),
 dict(id='c_ech', isl='D6', r=1, icon='frog', name='Ếch ngồi đáy giếng', src='Ếch ngồi đáy giếng – Trang Tử', d='Chú ếch tưởng cái giếng là cả thế giới, cho đến khi nghe rùa kể về biển đông.'),
 dict(id='c_hoco', isl='D6', r=2, icon='tiger', name='Con hổ có nghĩa', src='Con hổ có nghĩa – Vũ Trinh', d='Con hổ biết đền ơn người đã giúp mình, một câu chuyện về lòng biết ơn.'),
 dict(id='c_thomoc', isl='D6', r=1, icon='cow', name='Trâu kéo cày', src='Gợi từ "Đẽo cày giữa đường"', d='Trâu là bạn nhà nông. Cái cày phải đẽo đúng thì trâu mới kéo được.'),
 dict(id='c_hokhanh', isl='D7', r=2, icon='axolotl', name='Kỳ giông hang động', src='Gợi từ "Dấu ấn Hồ Khanh"', d='Sinh vật nhỏ bé sống trong lòng hang tối, nhắc em về những hang động kì vĩ của Phong Nha – Kẻ Bàng.'),
 dict(id='c_cotutu', isl='TT', r=3, icon='owl', name='Cú Tu Từ', src='Linh vật của web', d='Chú cú thông thái thuộc làu mọi biện pháp tu từ. Huyền thoại và bạn đồng hành của Đảo Tu từ.'),
 dict(id='c_khanlen', isl='LD', r=1, icon='penguin', name='Cánh cụt quàng khăn', src='Gợi từ đề luyện 1 "Chiếc khăn len của bà"', d='Trời lạnh đã có chiếc khăn len ấm áp, món quà không mua được ở đâu.'),
 dict(id='c_hatthoc', isl='LD', r=2, icon='hamster', name='Chuột giữ thóc', src='Gợi từ đề luyện 3 "Hạt thóc"', d='Chăm chỉ cất từng hạt thóc vàng cho mùa đông, chẳng bỏ phí hạt nào.'),
 dict(id='c_thukhoa', isl='LD', r=3, icon='rabbit', name='Thỏ ngọc Thủ khoa', src='Bạn đồng hành Đảo Luyện đề', d='Thỏ ngọc giương cao tấm bảng vinh danh người chinh phục mọi đề luyện.'),
]

# Ảnh minh hoạ văn bản (Envato Elements – Photos), tạo bằng build_vb.py
VBIMG = {
 'v1a': 'Chim bói cá đậu trên cành khô bên mặt nước',
 'v1b': 'Tổ ong mật lớn bám trên cành cây trong rừng',
 'v1c': 'Bầu trời đầy sao trên cánh đồng lúa và dãy núi',
 'v2a': 'Núi rừng xanh chìm trong mây trắng',
 'v2b': 'Đĩa xôi nếp trắng trên lá chuối',
 'v2c': 'Chiếc xuồng nằm giữa rặng dừa nước miền Tây',
 'v3a': 'Một người nhắm mắt thưởng thức hương hoa trong vườn',
 'v3b': 'Hai cây cao đứng cạnh nhau trên đồi cỏ',
 'v3c': 'Thuyền đánh cá trên biển lúc mặt trời mọc',
 'v4a': 'Những bông hoa tím biếc mọc giữa dòng nước',
 'v4b': 'Đường đất nhỏ giữa cánh đồng lúa xanh và hàng dừa',
 'v4c': 'Con đường núi uốn lượn giữa hai sườn núi',
 'p1': 'Bà ngồi đan len bên cửa sổ',
 'p2': 'Người đội nón lá chở đầy hoa đào, hoa cúc ngày Tết',
 'p3': 'Bông lúa chín vàng trĩu hạt',
}
for k, alt in VBIMG.items():
    d = TOPICS[k] if k in TOPICS else PASSAGES[k]
    d['img'] = f'assets/vb/{k}.jpg'; d['alt'] = alt
for t, ps in (('de1', 'p1'), ('de2', 'p2'), ('de3', 'p3')):
    TOPICS[t]['img'] = PASSAGES[ps]['img']; TOPICS[t]['alt'] = PASSAGES[ps]['alt']

out = dict(islands=ISLANDS, topics=TOPICS, areas=AREAS, questions=Q, cards=CARDS, passages=PASSAGES)
json.dump(out, open(os.path.join(HERE,'content.json'),'w'), ensure_ascii=False)
from collections import Counter
print(len(Q), Counter(q['topic'] for q in Q), Counter(q['kind'] for q in Q), len(CARDS))
