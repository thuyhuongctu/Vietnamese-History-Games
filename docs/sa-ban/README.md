# Sa bàn đất sét — nguồn dựng ảnh bìa

Ảnh bìa Bắc Hải Đảo trên trang cổng được chụp từ sa bàn 3D dựng bằng mã (three.js có sẵn trong
`lib/`), không dùng mô hình, ảnh hay dịch vụ tạo ảnh bên ngoài:

| Ảnh | Cảnh | Lệnh mở |
|---|---|---|
| `assets/portal/bac-hai-dao-3d-v2.webp` | Thuyền buồm cánh dơi giữa đảo đá vôi vịnh Bắc Bộ | `sa-ban.html?canh=bac-hai-dao` |
| `assets/portal/cho-noi-v2.webp` | Xuồng ba lá chở trái cây bên ghe bầu, bờ sông dừa nước | `sa-ban.html?canh=cho-noi` |

Cách dựng lại: mở `sa-ban.html` trong trình duyệt ở khung 1600 × 1000, chụp màn hình thành
PNG, rồi chạy `python3 hau-ky.py <ảnh.png> <ảnh.webp> <đầu dải nét> <cuối dải nét>` để thêm
hiệu ứng mô hình thu nhỏ (mờ trên dưới, tối nhẹ bốn góc) và xuất WebP 1200 × 750.
Từ 28/12/2026 trang cổng không còn dùng `cho-noi-v2.webp`: ảnh bìa Chợ Nổi nay là
`assets/portal/cho-noi-v3.webp`, ghép từ chính các tượng đất sét đang dùng trong game (ghe trái
cây, khóm, xoài, chuối, gỗ trôi, Hương chèo xuồng) trên nền sông vẽ bằng Pillow, cho bìa và
game cùng một hình. Tệp `cho-noi-v2.webp` và cảnh `?canh=cho-noi` giữ lại làm tư liệu.
Cùng ngày, ảnh bìa được ghép lại thành `assets/portal/cho-noi-v4.webp` với bố cục mới: đủ bảy món
nông sản của game (thêm dừa, dưa hấu, bánh mì, bó lúa) rơi thành dòng từ ghe xuống xuồng. Tệp
`cho-noi-v3.webp` giữ lại, không còn trang nào dùng.

Ảnh chụp màn hình game cũ `bac-hai-dao-3d.webp` vẫn giữ nguyên nhưng không còn trang nào dùng: từ
28/12/2026 thư viện ảnh của trang giới thiệu dùng ảnh chụp lại `bac-hai-dao-3d-choi-v2.webp`. Ảnh `cho-noi.webp` (bản emoji) cũng giữ nguyên nhưng không còn trang nào dùng:
từ 28/12/2026 trang giới thiệu Chợ Nổi dùng `cho-noi-man-dau-v2.webp`, chụp lại màn mở đầu ở
1280 × 800 sau khi game chuyển sang tượng đất sét.
