"""
Module tập trung cấu hình MySQL.

Đọc thông tin kết nối từ biến môi trường (file `.env` ở thư mục gốc dự án).
Mục đích: tránh hardcode mật khẩu trong code và dễ deploy ở môi trường khác.

Cách dùng:
    from db_config import get_db_config
    cfg = get_db_config(database="ChatboxDb")
    conn = mysql.connector.connect(**cfg)
"""
from __future__ import annotations

import os
from typing import Any, Dict, Optional

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass


def get_db_config(database: Optional[str] = None) -> Dict[str, Any]:
    """Trả về dict config dùng cho mysql.connector.connect(**cfg)."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": database or os.getenv("DB_NAME", "ChatboxDb"),
        "charset": "utf8mb4",
    }


def get_rasa_db_config() -> Dict[str, Any]:
    """Cấu hình cho database lưu training data của Rasa (`rasa_data`)."""
    return get_db_config(database=os.getenv("RASA_DB_NAME", "rasa_data"))
