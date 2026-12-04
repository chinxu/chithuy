# Hướng dẫn cài đặt web "Hành trình Tu từ 7"

Tệp `index.html` chạy được ngay ở **chế độ chạy thử**: mở bằng trình duyệt là dùng được, có sẵn tài khoản mẫu (mật khẩu `123456`): `gv` (giáo viên), `an`, `binh`, `chi`, `dung`, `em` (học sinh), lớp 7/1 mã `TUTU7A`, mã giáo viên `GV2026`.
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

## Cách dùng
- Giáo viên đăng ký (chọn "Giáo viên", nhập mã giáo viên) → **Tạo lớp** → đưa **mã lớp** cho học sinh.
- Học sinh đăng ký (chọn "Học sinh", nhập mã lớp) → vào học.
- Tên đăng nhập: chữ không dấu, số, dấu chấm, gạch dưới (vd `an.nguyen`). Mật khẩu ít nhất 6 ký tự.
- Học sinh quên mật khẩu: giáo viên vào Firebase → Authentication → tìm `tendangnhap@tutu7.app` → xóa tài khoản; học sinh đăng ký lại (tiến độ cũ sẽ mất), hoặc đổi mật khẩu thủ công trong Console.

## Lưu ý
- Điểm bài học và bài kiểm tra được chấm ngay trên máy học sinh, đáp án nằm trong tệp web. Phù hợp để luyện tập và kiểm tra lấy điểm động viên, chưa nên dùng cho kiểm tra lấy điểm chính thức.
- Gói Firebase miễn phí (Spark) đủ cho vài lớp học.
