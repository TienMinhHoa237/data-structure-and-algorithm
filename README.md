# Lộ trình luyện giải thuật

**Tiếng Việt** | [English](README.en.md)

Bài **Kiểm tra chẵn lẻ** chạy qua stdin và stdout. Ba bài LeetCode tuần 1
dùng chữ ký hàm của LeetCode. Mỗi bài có đề quy định input/output và bộ
`pytest` riêng. Người giải nộp `solution.py` và `explanation.tex` cùng PR.

| File | Nội dung |
| --- | --- |
| `problems/parity/problem.md` | Đề, ràng buộc và định dạng input/output |
| `tests/parity/` | Test so sánh stdout với output trong `cases.json` |
| `tests/0001-two-sum/`, `tests/0217-contains-duplicate/`, `tests/0242-valid-anagram/` | Ví dụ công khai, ca biên và test sinh bằng seed cố định |
| `problems/parity/solution.py` | Lời giải Python mẫu |
| `problems/parity/explanation.tex` | Ý tưởng, ví dụ và độ phức tạp bằng LaTeX |
| `roadmap.json` | Danh sách trích từ Excel để bổ sung bài sau |

## Chạy thử

Cài [uv](https://docs.astral.sh/uv/getting-started/installation/), Git 2.38+
và Pandoc 3+. Trên Ubuntu 24.04, cài Pandoc bằng `sudo apt install pandoc`.
`uv` dùng Python 3.12 theo `.python-version` và cài thư viện theo `uv.lock`.
Chạy từ gốc repo.

```bash
uv sync --locked
uv run --locked pytest -q
uv run --locked python -m practice.check --site-dir _site
uv run --locked python -m http.server 8000 --directory _site
```

Để chạy riêng một bộ test, dùng `uv run --locked pytest tests/0001-two-sum -q`.
`pytest` báo `SKIPPED` cho bài chưa có `solution.py`. Để kiểm tra cả Python và
LaTeX cho một bài nộp, dùng `uv run --locked python -m practice.check 0001-two-sum`.

Mở [bản xem trước](http://localhost:8000/) và dùng nút **VI / EN** để đổi ngôn
ngữ. Tab **Tổng quan** hiển thị số bài đã xong, số còn lại, tần suất hoàn thành
trong 8 tuần gần nhất và nhật ký PR. Tab **Bài tập** có tìm kiếm và lọc trạng
thái. Trình duyệt tải MathJax để hiển thị công thức.

GitHub Actions ghi thời điểm mở PR trong phần tổng kết của PR. Sau khi PR
được merge và trang được deploy, nhật ký trên Pages hiển thị cả thời điểm mở
và merge theo giờ Việt Nam (UTC+7). Biểu đồ đếm mỗi bài vào tuần merge PR
được ghi nhận. Bài mẫu được tính cùng 114 bài LeetCode. Các mục ôn tập tự chọn
nằm ngoài số bài.

## Đưa bản thử lên GitHub

1. Tạo repo rỗng trên GitHub và cấu hình remote `origin`. Để thử quy trình có
   ghi nhận tác giả, commit dự án lên `main` với đề và test trước.

   ```bash
   git add .github .gitignore .python-version pyproject.toml uv.lock README.md README.en.md \
     practice roadmap.json site tests problems/*/problem*.md
   git commit -m "Set up algorithm practice and Pages"
   git push -u origin main
   ```

2. Trong **Settings → Pages → Build and deployment → Source**, chọn
   **GitHub Actions**. Nếu lần chạy đầu diễn ra trước bước này, chạy lại
   workflow **Submission CI and Pages** từ tab **Actions**.
3. Trong **Settings → General → Pull Requests**, bật **Allow squash merging**.
   Sau lần CI đầu tiên, vào **Settings → Rules → Rulesets** và đặt quy tắc
   cho `main`: yêu cầu PR, yêu cầu check **Check submissions** pass, và yêu
   cầu nhánh cập nhật với `main` trước khi merge.
4. Tạo nhánh bài mẫu rồi commit lời giải và các bản giải thích.

   ```bash
   git switch -c demo/parity
   git add problems/parity/solution.py problems/parity/explanation*.tex
   git commit -m "Solve parity and explain the solution"
   ```

5. Cập nhật mốc so sánh rồi chạy preflight. Chuỗi lệnh sau chỉ push và mở PR
   nếu bản ghép thử với `origin/main` qua tất cả test và dựng được phần giải
   thích. Lệnh cuối cần GitHub CLI đã đăng nhập. Nếu mở PR từ giao diện
   GitHub, chạy hai lệnh đầu và push trước.

   ```bash
   git fetch origin &&
   uv run --locked python -m practice.preflight origin/main &&
   git push -u origin HEAD &&
   gh pr create --base main --fill
   ```

6. Xem **Checks** trên PR để thấy tác giả và kết quả. Khi check xanh, chọn
   **Squash and merge**. Workflow trên `main` kiểm tra lại rồi xuất bản trang.
   Bài chẵn lẻ sẽ hiển thị **Đã xong** cùng người mở PR, link PR, giờ mở và giờ merge.

GitHub cho phép người dùng mở PR từ giao diện trước khi có kết quả CI.
Preflight đặt điều kiện trước khi mở PR qua chuỗi lệnh ở trên. Ruleset trên
GitHub đặt điều kiện trước khi merge. Nếu có thay đổi trên `main` sau lúc
chạy preflight, GitHub sẽ kiểm tra lại bản ghép mới.

## Thêm bài

Tạo `problems/<slug>/problem.md` và `tests/<slug>/test_<ten_bai>.py` trước.
Với bài LeetCode, dùng fixture `solution` để gọi phương thức đúng chữ ký
trong lớp `Solution`. Viết ví dụ công khai, ca biên theo ràng buộc và test
sinh ngẫu nhiên có seed cố định khi phù hợp. Với bài stdin/stdout như chẵn
lẻ, test so sánh output theo byte, kể cả dấu cách và ký tự xuống dòng.
Khi đề cho phép nhiều đáp án, test kiểm tra điều kiện hợp lệ theo đề.

Khi nộp bài, thêm cùng lúc `solution.py` theo giao diện của đề và
`explanation.tex`. File LaTeX dùng văn bản, các mục và công thức Pandoc hỗ
trợ. Workflow ghi nhận tác giả của PR đã merge đầu tiên chứa thay đổi ở cả
hai file. Các chỉnh sửa tiếp theo giữ nguyên tác giả đã ghi nhận.

Với bài trong Excel, dùng slug gồm ID có ít nhất bốn chữ số và slug LeetCode,
ví dụ `0001-two-sum`, để trang cập nhật mục có sẵn khi bài được nộp. Có thể
thêm `problem.en.md` và `explanation.en.tex` để cung cấp bản dịch tiếng Anh.
Khi thiếu bản dịch, trang tiếng Anh hiển thị nội dung gốc với nhãn ngôn ngữ.
