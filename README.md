# everything

Repo dùng chung cho nhiều mục đích. GitHub Pages (PWA, thêm được vào màn hình chính trên điện thoại): https://phamtanlong.github.io/everything/

- [`katie-sdcard/`](katie-sdcard/): danh sách bài trên thẻ nhớ loa của Katie (số thứ tự + tên).
  Cập nhật sau khi đổi nội dung thẻ: cắm thẻ, chạy `python3 katie-sdcard/build.py`, commit `katie-sdcard/index.html`.
  Tên bài có link YouTube lấy từ `katie-sdcard/youtube.json`; thêm tập mới thì chạy lại
  `python3 scripts/youtube_links.py` trong thư mục KatieNewAudio trước khi build.
  Thêm level truyện Raz-Kids mới thì khai báo số bài đầu tiên của level đó trong `STORY_LEVELS` (`build.py`).
- Trang chủ còn link tới [Katie Phonics](https://phamtanlong.github.io/katie-phonics/) và [Katie học vẽ](https://phamtanlong.github.io/katie-drawing/) (mã nguồn: [katie-drawing](https://github.com/phamtanlong/katie-drawing)).

Thêm trang mới dạng PWA: tạo thư mục có `manifest.webmanifest` riêng, tạo icon emoji bằng
`python3 tools/make_icons.py 🐷 '#ffb3cc' <thư-mục>`, và đăng ký service worker chung `../sw.js`.
