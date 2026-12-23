# Quà Noel

Một món quà Giáng sinh tương tác 3D, chạy trên trình duyệt máy tính và điện thoại. Mở `index.html` là xem được, không cần cài đặt hay kết nối mạng.

## Sửa nội dung

1. Sửa chữ trong `nguon/noi-dung.md`, ảnh đặt trong `anh/`.
2. Cài Pillow nếu chưa có: `python3 -m pip install Pillow`
3. Chạy `python3 nguon/tao-qua.py` để tạo lại `index.html`.

Quà của Hoài Trân (`/hoaitran`): sửa `nguon/noi-dung-hoaitran.md`, ảnh trong `hoai_tran/`, rồi chạy `python3 nguon/tao-qua.py hoaitran`. Màu nền và hiệu ứng riêng nằm trong `nguon/giao_dien_hoaitran.py`.

## Cấu trúc

- `index.html`: món quà hoàn chỉnh, đã gồm ảnh và phông chữ
- `anh/`: ảnh đã xóa thông tin vị trí và thiết bị
- `nguon/mau.html`: hiệu ứng, bố cục, nhạc
- `nguon/noi-dung.md`: toàn bộ chữ trên thiệp
- `nguon/tao-qua.py`: ghép tất cả thành `index.html`

Phông chữ: Dancing Script và Be Vietnam Pro (SIL Open Font License). Nhạc: "Silent Night", Franz Gruber, 1818.
