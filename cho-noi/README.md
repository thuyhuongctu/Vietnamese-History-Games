# Chợ Nổi — Phiên Chợ Trên Sông 🛶

Trò chơi nhanh tay (arcade catcher) lấy bối cảnh **chợ nổi miền Tây thời khẩn hoang
Đất Phương Nam (thế kỷ 19)**: ghe bầu chạy ngang thả nông sản, người chơi chèo
xuồng ba lá hứng cho đầy khoang trước khi tan chợ.

## Cách chơi
- **⬅️ ➡️ phím mũi tên** hoặc **rê / chạm màn hình** để chèo xuồng.
- Hứng nông sản: dừa, chuối **+1** · dưa hấu, xoài **+2** · khóm, lúa **+3**.
- Né gỗ trôi: **−5 điểm** và rung màn hình.
- Phiên chợ dài **90 giây**; chợ càng về trưa ghe thả càng dặt dìu, hàng rơi càng nhanh.
- Kỷ lục lưu trong trình duyệt (`localStorage`).

## Kỹ thuật
- Trò chơi **đầu tiên trong cổng dựng bằng [Phaser 3](https://phaser.io/)** (v3.90.0,
  giấy phép MIT) — engine được vendor tại `../assets/vendor/phaser.min.js`,
  không phụ thuộc CDN nên vẫn chạy ngoại tuyến qua service worker.
- Arcade Physics cho chuyển động rơi và va chạm xuồng–hàng.
- Đồ hoạ, ảnh WebP nền trong suốt trong `assets/`:
  - Xuồng người chơi (`huong-cheo-xuong.webp`, 21 khung): tờ tranh động Hương chèo xuồng, lấy từ
    `assets/img/tranh-dong/huong-cheo-thuyen-v3.webp` của kho Je-mappelle-Huong.
  - Ghe thả hàng (`ghe-hang-bong.webp`, 25 khung): tờ tranh động ghe hàng bông có cô Hương và thầy Tú, lấy từ
    `assets/character/tranh-dong/huong-tu-ghe-cheo-v2.webp` của kho BizOn. Kho BizOn thuộc bản quyền chung của
    Đỗ Thùy Hương và Phan Anh Tú, và nhân vật thầy Tú là của kho ấy; tệp này vì thế không nằm trong phần bản quyền
    riêng của kho này.
  - Phần hình của cả hai tờ do **Google Gemini** sinh ra từ nhân vật đất sét (tách nền bằng mã); ghi nhận gốc nằm ở
    `THIRD-PARTY.md` và `assets/models/SOURCES.md` của hai kho nguồn. Ở đây chỉ xếp lại lưới khung (5 và 4 cột thay vì
    8) cho mỗi cạnh ảnh không quá 2048 px, rồi nén lại WebP chất lượng 90.
  - Sáu món nông sản và khúc gỗ trôi do mã vẽ: dựng bằng three.js rồi chụp lại bằng `../tools/ve-cho-noi-dat-set.html`,
    không qua mô hình tạo ảnh.
  - Nền sông phù sa vẫn vẽ bằng `Graphics`; biểu tượng trong chữ (🧺 ⏱ 🏆 🌴…) vẫn là emoji.
- Âm thanh ngũ cung (C–D–E–G–A) sinh bằng WebAudio, đồng bộ chất nhạc với
  Vân Đồn và Bắc Hải Đảo.
- Ba scene: `ManMoDau` → `ManChoi` → `ManTanCho`; khung 480×720 co giãn
  theo màn hình (`Phaser.Scale.FIT`).

## Bối cảnh sử liệu
Thế kỷ 19, lưu dân người Việt theo kênh rạch tiến vào khẩn hoang đồng bằng
sông Cửu Long. Đường bộ chưa mở, ghe xuồng là chân đi — người mua kẻ bán
tụ lại giữa sông thành **chợ nổi**, treo *cây bẹo* trước mũi ghe:
"treo hàng gì, bán hàng nấy".
