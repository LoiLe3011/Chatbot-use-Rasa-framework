# PTIT Student Handbook Chatbot

> Chatbot tiếng Việt trả lời câu hỏi về Sổ tay sinh viên PTIT, kết hợp **Rasa** (NLU + dialogue management) với **Sentence-Transformers + FAISS** (semantic search) làm hai engine song song.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Rasa](https://img.shields.io/badge/Rasa-3.6-purple.svg)
![Flask](https://img.shields.io/badge/Flask-2.3-lightgrey.svg)
![SBERT](https://img.shields.io/badge/SentenceTransformers-2.2-orange.svg)
![FAISS](https://img.shields.io/badge/FAISS-1.7-green.svg)
![MySQL](https://img.shields.io/badge/MySQL-8-blue.svg)

---

## 1. Giới thiệu

Dự án xây dựng một trợ lý ảo trả lời các câu hỏi của sinh viên Học viện Công nghệ Bưu chính Viễn thông (PTIT) dựa trên nội dung **Sổ tay sinh viên** (~1.2MB PDF).

Khác với các bài thực hành Rasa thông thường, dự án có một số điểm mở rộng đáng chú ý:

- **Custom Rasa Component + Custom Recipe** đọc training data trực tiếp từ **MySQL** thay vì YAML, cho phép quản lý intent/entity/response qua database.
- **Fine-tune `SentenceTransformer`** (`distiluse-base-multilingual-cased-v2`) trên cặp câu sinh từ Sổ tay sinh viên, dùng `MultipleNegativesRankingLoss`.
- **Dual engine**: người dùng có thể chọn engine `rasa` (intent + action) hoặc `st` (semantic retrieval qua FAISS) ngay trên web UI.
- **Pipeline đánh giá** offline (`evaluate_datatest.py`) với báo cáo CSV/Markdown.
- **Tiền xử lý tiếng Việt** (chuẩn hoá unicode, sửa lỗi chính tả nhẹ) trong `spelling.py` / `normalize_datatest.py`.

---

## 2. Kiến trúc tổng quan

```text
                ┌──────────────────────────────────────┐
                │            Flask web app             │
                │              (main.py)               │
                │  http://localhost:8080               │
                └──────────────┬───────────────────────┘
                               │ /api/chat (engine = rasa | st)
                ┌──────────────┴───────────────────────┐
                │                                      │
                ▼                                      ▼
   ┌──────────────────────┐               ┌────────────────────────┐
   │  Rasa NLU + Core     │               │  Sentence-Transformers │
   │  (port 5002)         │               │  + FAISS  (in-process) │
   │  - DIET intent       │               │  - Encode query        │
   │  - Rules / Stories   │               │  - Top-k retrieval     │
   │  - Custom actions    │               │                        │
   │    (port 5055) ──────┼──► MySQL ◄────┤  Corpus = handbook txt │
   │                      │   ChatboxDb    │                        │
   └──────────────────────┘               └────────────────────────┘
```

Một số custom component Rasa nằm ở `Chatbot/Rasa/RasaData/components/` (`DatabaseTrainingComponent`) và recipe register ở `recipes.py`.

---

## 3. Tính năng

- Phân loại intent tiếng Việt với DIETClassifier + ResponseSelector + FallbackClassifier.
- Truy xuất câu trả lời từ MySQL theo `intent → answer`.
- Tìm kiếm ngữ nghĩa (semantic search) qua FAISS index tự build.
- Fine-tune model SBERT trên dữ liệu in-domain (sổ tay sinh viên).
- Đánh giá định lượng (cosine similarity, accuracy) với `dataTest.jsonl` (130 items).
- Web UI đơn giản (Flask + Jinja) cho phép so sánh hai engine.

---

## 4. Stack công nghệ

| Lớp                     | Công nghệ                                                            |
| ----------------------- | -------------------------------------------------------------------- |
| NLU / Dialogue          | Rasa 3.6, rasa-sdk                                                   |
| Embedding / retrieval   | `sentence-transformers` (distiluse multilingual), FAISS              |
| Data / preprocessing    | PyPDF2, regex, NumPy, custom Vietnamese normalizer                   |
| Backend / orchestration | Flask, `subprocess` (spawn Rasa servers), `python-dotenv`            |
| Persistence             | MySQL 8 (intents, examples, rules, stories, responses, FAQ answers) |
| Tooling                 | PowerShell startup scripts, `evaluate_datatest.py`                   |

---

## 5. Cấu trúc thư mục

```text
ChatbotRasa/
├── README.md                       ← bạn đang đọc
├── requirements.txt                ← dependencies (gộp)
├── .env.example                    ← template biến môi trường
├── .gitignore
└── Chatbot/
    └── Rasa/
        ├── main.py                 ← Flask entrypoint, spawn Rasa servers
        ├── precise_chatbot.py      ← SBERT + FAISS retrieval bot
        ├── data_processor.py       ← Sinh cặp câu training từ handbook
        ├── spelling.py             ← Vietnamese text normalization
        ├── evaluate_datatest.py    ← Pipeline đánh giá offline
        ├── normalize_datatest.py   ← Chuẩn hoá test set
        ├── handbook_summary.txt    ← Corpus đã preprocess
        ├── student_handbook.pdf    ← Tài liệu gốc
        ├── templates/index.html    ← Web UI
        ├── datasets/               ← Training pairs + test set + báo cáo eval
        ├── models/ptit-sbert/      ← Artifact SBERT (weights gitignored)
        └── RasaData/               ← Rasa project
            ├── config.yml          ← Pipeline + policies
            ├── domain.yml          ← Intents / entities / responses / slots
            ├── credentials.yml
            ├── endpoints.yml
            ├── data/               ← nlu / rules / stories
            ├── actions/actions.py  ← Custom actions
            ├── components/         ← DatabaseTrainingComponent
            ├── database/schema2.sql
            ├── script/             ← Migrate YAML ↔ MySQL
            ├── recipes.py          ← Custom Rasa recipe
            ├── database_trainer_v2.py
            ├── db_config.py        ← Đọc DB config từ env
            └── models/             ← Trained Rasa models (gitignored)
```

---

## 6. Cài đặt

### Yêu cầu hệ thống

- Python 3.8 – 3.10
- MySQL 8 đang chạy local (chỉ bắt buộc nếu dùng action lấy câu trả lời từ DB)
- ~3 GB free disk (cho dependencies)

### Bước 1: Clone và tạo virtualenv

```powershell
git clone https://github.com/<your-username>/ChatbotRasa.git
cd ChatbotRasa

python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Bước 2: Cài dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

> Nếu cài torch lỗi, dùng bản CPU:
> `pip install --upgrade --index-url https://download.pytorch.org/whl/cpu torch`

### Bước 3: Cấu hình biến môi trường

```powershell
Copy-Item .env.example .env
notepad .env   # Điền DB_PASSWORD, các port nếu cần
```

### Bước 4: (Tuỳ chọn) Khởi tạo MySQL

```powershell
mysql -u root -p < Chatbot\Rasa\RasaData\database\schema2.sql
```

### Bước 5: Tải / train model SBERT

Repo này **không commit weights SBERT (~520 MB)**. Có hai lựa chọn:

- **Train lại** từ Sổ tay sinh viên:

  ```powershell
  cd Chatbot\Rasa
  python precise_chatbot.py --train
  ```

- Hoặc đặt model đã train sẵn vào `Chatbot/Rasa/models/ptit-sbert/`.

### Bước 6: Train Rasa

```powershell
cd Chatbot\Rasa\RasaData
rasa train
```

### Bước 7: Chạy toàn bộ services

```powershell
cd Chatbot\Rasa
.\start_all.ps1
```

Hoặc chạy thủ công 3 terminal:

```powershell
# Terminal 1 — Action server
cd Chatbot\Rasa\RasaData
rasa run actions --port 5055

# Terminal 2 — Rasa server
cd Chatbot\Rasa\RasaData
rasa run --enable-api --cors "*" --port 5002

# Terminal 3 — Flask web
cd Chatbot\Rasa
python main.py
```

Truy cập: <http://localhost:8080>

---

## 7. Đánh giá (Evaluation)

Test set: 130 cặp câu hỏi – câu trả lời trong `Chatbot/Rasa/datasets/dataTest.jsonl`, đánh giá hai chỉ số chính:

- **Cosine similarity** giữa embedding câu trả lời sinh ra và câu trả lời gold.
- **Top-k accuracy** với engine semantic search.

Chạy lại đánh giá:

```powershell
cd Chatbot\Rasa
python evaluate_datatest.py
```

Kết quả lưu tại `Chatbot/Rasa/evaluation_report.csv` và `Chatbot/Rasa/datasets/eval/`.

---

## 8. Một số quyết định kỹ thuật

- **Dual-engine** giúp xử lý cả câu hỏi đóng (intent rõ ràng – Rasa) lẫn câu hỏi mở/diễn đạt tự do (semantic – SBERT). Khi `rasa` rơi vào `nlu_fallback`, hệ thống fallback sang SBERT.
- **DB-driven training data**: dùng custom Rasa component để tách training data khỏi YAML, dễ chỉnh sửa qua giao diện hoặc bulk-import.
- **`MultipleNegativesRankingLoss`** chọn vì tận dụng được các cặp (question, answer) làm in-batch negatives, không cần label hard-negative.
- **Vietnamese-aware preprocessing**: chuẩn hoá Unicode NFC, mapping y/i, gộp tổ hợp dấu để tăng độ ổn định khi tokenize.

---

## 9. Lộ trình cải tiến (Roadmap)

- [ ] Thay DIETClassifier bằng `LaBSE` / `PhoBERT` cho intent classification.
- [ ] Tracker store + event broker (Redis) để chạy production.
- [ ] CI: `rasa data validate` + pytest cho `evaluate_datatest.py`.
- [ ] Dockerfile + `docker-compose` cho 3 service.
- [ ] Frontend React (đã prototype riêng) → tích hợp lại.

---

## 10. Giấy phép

Dự án phát hành theo giấy phép MIT — xem [LICENSE](LICENSE).

---

## 11. Tác giả

- Sinh viên PTIT — dự án cá nhân phục vụ học tập NLP / Conversational AI.
- Mọi góp ý / pull request đều được hoan nghênh.
