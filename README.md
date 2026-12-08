# Hướng dẫn cài đặt web "Hành trình Tiếng Việt 7"

Tệp `index.html` chạy được ngay ở **chế độ chạy thử**: mở bằng trình duyệt là dùng được, có sẵn tài khoản mẫu (mật khẩu `123456`): `gv` (giáo viên), `an`, `binh`, `chi`, `dung`, `em` (học sinh), lớp 7/1 mã `TUTU7A`, mã giáo viên `GV2026`. Trang phụ huynh mẫu: thêm `#ph-AN7A2026` vào cuối địa chỉ web.
Ở chế độ này dữ liệu chỉ nằm trên máy đang mở. Để cả lớp dùng chung, làm 5 bước dưới đây.

## 1. Tạo dự án Firebase
- Vào https://console.firebase.google.com → **Add project** (vd: `tutu7`).
- Mục **Build → Authentication → Get started → Sign-in method** → bật **Email/Password**.
- Mục **Build → Firestore Database → Create database** → chọn vùng `asia-southeast1` (Singapore) → **Production mode**.

## 2. Dán luật bảo mật
- Firestore → tab **Rules** → xóa nội dung cũ, dán toàn bộ tệp `firestore.rules` → **Publish**.

## 3. Tạo mã giáo viên
- Firestore → tab **Data** → **Start collection** → Collection ID: `teacherKeys`.
- Document ID: đặt một mã bí mật, vd `TAYSON-NV-2026` (chính là mã giáo viên nhập khi đăng ký). Thêm một trường bất kỳ, vd `note` = `GV Ngữ văn`.
- Mỗi mã dùng được cho nhiều giáo viên. Muốn khóa đăng ký giáo viên thì xóa document đó.

## 4. Gắn cấu hình vào web
- **Project settings** (bánh răng) → **Your apps** → biểu tượng `</>` để thêm Web app → sao chép `firebaseConfig`.
- Mở `index.html` bằng Notepad, tìm dòng `window.FIREBASE_CONFIG = {...}` ở đầu tệp, dán các giá trị `apiKey`, `authDomain`, `projectId`, `appId` vào.

## 5. Đưa lên mạng (GitHub Pages)
- Tạo repository mới, tải `index.html` lên → **Settings → Pages** → chọn nhánh `main` → Save.
- Firebase → **Authentication → Settings → Authorized domains** → thêm tên miền `xxx.github.io`.

## Nội dung hiện có
- Bản đồ 10 đảo theo 10 bài SGK Ngữ văn 7 (Kết nối tri thức) + Đảo Tu từ luyện thêm.
- Đảo 1 (Bầu trời tuổi thơ) và Đảo 2 (Khúc nhạc tâm hồn): 6 chủ đề, 84 câu hỏi mới, mỗi chủ đề 5 ải + rương.
- Đảo Tu từ: 56 câu từ ngân hàng câu hỏi biện pháp tu từ.
- Các đảo 3–10 hiện "đang soạn".

## Tính năng
- Học sinh: bản đồ đảo, đường vượt ải 1–3 sao, rương thưởng, nút "Tại sao?", Linh thẻ + túi mù + nhân vật đồng hành, 5 trò chơi (Mở rương, Câu kho báu, Pha phép thuật, Chăm vườn chữ, Cây đa lớp em), radar năng lực, Điểm nổi bật, huy hiệu, xếp hạng lớp, bài kiểm tra, hộp thư.
- Phụ huynh: mở đường dẫn có mã kết nối của con (Hồ sơ → Phụ huynh, có mã QR), không cần tài khoản.
- Giáo viên: tạo lớp, bảng tiến độ, radar từng em, gửi nhận xét/nhắc nhở, báo cáo tuần chép sang Zalo, tạo bài kiểm tra và xem kết quả.

## Cách dùng
- Giáo viên đăng ký (chọn "Giáo viên", nhập mã giáo viên) → **Tạo lớp** → đưa **mã lớp** cho học sinh.
- Học sinh đăng ký (chọn "Học sinh", nhập mã lớp) → vào học.
- Tên đăng nhập: chữ không dấu, số, dấu chấm, gạch dưới (vd `an.nguyen`). Mật khẩu ít nhất 6 ký tự.
- Học sinh quên mật khẩu: giáo viên vào Firebase → Authentication → tìm `tendangnhap@tutu7.app` → xóa tài khoản; học sinh đăng ký lại (tiến độ cũ sẽ mất), hoặc đổi mật khẩu thủ công trong Console.

## Soạn đề kiểm tra
- Giáo viên vào **Bài kiểm tra → + Soạn đề mới**.
- Thêm câu hỏi theo 3 cách: nhập từ file Excel (tải **file Excel mẫu** ngay trên trang), thêm từng câu trực tiếp, hoặc lấy câu từ ngân hàng của web.
- 6 loại mục: VB (văn bản dùng chung), TN (trắc nghiệm), DS (đúng/sai), TLN (trả lời ngắn), NOI (nối cột), TL (tự luận).
- Đặt giờ mở và giờ đóng đề, chọn các lớp được giao. Sau này bấm **Sửa đề** hoặc **Giao thêm lớp** để thêm lớp.
- Học sinh chỉ làm được trong khung giờ mở. Bài được lưu tự động; hết giờ hoặc tới giờ đóng đề thì tự nộp.
- Câu tự luận: giáo viên chấm trong **Kết quả → Chấm bài**.
- Nếu đã dán luật Firestore từ trước, hãy dán lại tệp `firestore.rules` mới (giáo viên cần quyền ghi điểm tự luận vào bài làm).

## Lưu ý
- Ai có mã kết nối phụ huynh đều xem được báo cáo của em đó, nên chỉ gửi mã cho đúng phụ huynh.
- Điểm bài học và bài kiểm tra được chấm ngay trên máy học sinh, đáp án nằm trong tệp web. Phù hợp để luyện tập và kiểm tra lấy điểm động viên, chưa nên dùng cho kiểm tra lấy điểm chính thức.
- Gói Firebase miễn phí (Spark) đủ cho vài lớp học.

## Hình ảnh và âm thanh

Thư mục `assets/` chứa nhân vật, Linh thẻ, đảo, đồ vật trò chơi và âm thanh, lấy từ nguồn miễn phí:

- Kenney (kenney.nl), giấy phép CC0.
- "Treasure Chest" của Tiny Speck (Glitch) trên OpenGameArt, CC0.
- "Running cartoon tiger sprint" của hylz trên OpenGameArt, CC-BY 4.0 (cần ghi công).

Chi tiết ở `assets/CREDITS.txt`. Khi chép web sang nơi khác, phải chép cả thư mục `assets/` cùng `index.html`.

## Nhạc nền
- Nút nốt nhạc trên thanh trên cùng: bật/tắt nhạc, chỉnh âm lượng, đổi bài. Trong màn làm bài có nút nốt nhạc cạnh nút "Tự đọc".
- Mỗi khu có nhạc riêng: bản đồ (vui nhẹ), làm bài (êm, chậm), sân chơi (nhanh hơn). Khoảng 2,5 phút tự đổi bài.
- Khi giọng đọc đang nói, nhạc tự hạ còn khoảng 15% rồi nâng lại từ từ sau khi đọc xong.
- Trang giáo viên không phát nhạc. Nhạc chỉ bắt đầu sau lần chạm/bấm đầu tiên (quy định của trình duyệt).
- Nguồn nhạc: OpenGameArt, giấy phép CC0 (xem `assets/CREDITS.txt`).
