
import sys
import os

# Thêm thư mục gốc vào sys.path để import được module ketnoi_db
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ketnoi_db.ketnoidb import connect_db

connect_db()