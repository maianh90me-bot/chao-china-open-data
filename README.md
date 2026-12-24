# Chao China: dữ liệu mở / open data

Kho này chứa các phần dữ liệu **không thuộc bản quyền của Chao China**, được ứng dụng học tiếng Trung Chao China sử dụng theo giấy phép mở của tác giả gốc. Ai cũng có thể tải về, dùng lại và chỉnh sửa theo đúng các giấy phép đó.

This repository holds the third-party, openly licensed data used in the Chao China Chinese-learning app, published in plain DRM-free form so anyone can reuse it under the original licences.

| Thư mục / folder | Nội dung / content | Nguồn / source | Giấy phép / licence |
|---|---|---|---|
| `audio-cmn/syllables/` | 1.567 âm tiết có thanh điệu / toned syllables, `syl-<pinyin><tone>.mp3` | [Audio-CMN](https://github.com/hugolpz/audio-cmn), Chen Wang | CC BY-SA 4.0 |
| `audio-cmn/words/` | 3.391 từ vựng / words, `cmn-<từ>.mp3` | [Audio-CMN](https://github.com/hugolpz/audio-cmn), Yue Tan | CC BY-SA 4.0 |
| `audio-cmn/words-trimmed/` | 19 từ đã cắt khoảng lặng / trimmed words | [Audio-CMN](https://github.com/hugolpz/audio-cmn), Yue Tan | CC BY-SA 4.0 |
| `hanzi-strokes/strokes.json` | Nét chữ và đường giữa nét của 2.203 chữ / stroke outlines and medians | [hanzi-writer-data](https://github.com/chanind/hanzi-writer-data), [Make Me a Hanzi](https://github.com/skishore/makemeahanzi), Arphic Technology | Arphic Public License |
| `hanzi-decomposition/decomposition.json` | Hai phần cấu tạo của 681 chữ / two-part decomposition | [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) `dictionary.txt` (Unihan, cjklib) | GNU LGPL v3 |
| `hanzi-decomposition/components.json` | Mọi bộ kiện của 1.940 chữ / all components | như trên / same | GNU LGPL v3 |

**Audio-CMN (CC BY-SA 4.0, 2015), Chen Wang, Yue Tan, Nicolas Vion, Hugo Pierre Lopez.**

## Chao China đã thay đổi gì / changes made (12/2026)

- `syllables/`, `words-trimmed/`: cắt khoảng lặng đầu và cuối, nén lại 24 kbps, 22,05 kHz. / Silence trimmed, re-encoded at 24 kbps, 22.05 kHz.
- `words/`: âm thanh giữ nguyên như bản gốc 24k-abr; tệp có thể có thêm thẻ thông tin. / Audio unchanged from the 24k-abr set; a metadata tag may have been added.
- Trong app, từ một chữ dùng lại bản ghi âm tiết tương ứng. / In the app, single-character words reuse the matching syllable recording.
- `strokes.json`: chọn các chữ dùng trong app và gộp thành một tệp. / Subset to the characters used in the app, merged into one file.
- `decomposition.json`, `components.json`: trích từ `dictionary.txt` và chuyển sang JSON. / Extracted from `dictionary.txt`, converted to JSON.

Khóa `_notice` trong mỗi tệp JSON là ghi chú giấy phép, không phải chữ Hán. / The `_notice` key in each JSON file is the licence notice, not a character.

## Giấy phép / licences

- `audio-cmn/`: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode), xem / see `audio-cmn/LICENSE.txt`.
- `hanzi-strokes/`: Arphic Public License, `hanzi-strokes/ARPHICPL.TXT`.
- `hanzi-decomposition/`: GNU LGPL v3, `LICENSE-LGPL.txt`, `LICENSE-GPL3.txt`.

Bài học, câu hỏi, đề thi, giao diện, linh vật và mã nguồn của Chao China không nằm trong kho này. / Chao China's own lessons, exams, UI, mascot and code are not included.
