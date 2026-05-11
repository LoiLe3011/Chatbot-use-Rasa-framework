#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re

import mysql.connector
from mysql.connector import Error

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

def extract_responses_from_actions():
    """Trích xuất tất cả responses từ file actions.py"""
    
    actions_file = "../actions/actions.py"
    
    if not os.path.exists(actions_file):
        print(f"❌ Không tìm thấy file: {actions_file}")
        return []
    
    responses = []
    
    try:
        with open(actions_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Tìm tất cả các class Action
        class_pattern = r'class\s+(Action\w+)\s*\(Action\):(.*?)(?=class\s+Action|\Z)'
        classes = re.findall(class_pattern, content, re.DOTALL)
        
        print(f"🔍 Tìm thấy {len(classes)} classes")
        
        for class_name, class_content in classes:
            # Tìm action name
            name_match = re.search(r'def\s+name\(self\)\s*->\s*Text:\s*return\s+"([^"]+)"', class_content)
            if not name_match:
                print(f"⚠️ Không tìm thấy action name trong {class_name}")
                continue
            action_name = name_match.group(1)
            
            # Tìm response text - tìm text = """..."""
            text_match = re.search(r'text\s*=\s*"""([^"]+)"""', class_content, re.DOTALL)
            if not text_match:
                print(f"⚠️ Không tìm thấy response text trong {class_name}")
                continue
            response_text = text_match.group(1)
            
            # Làm sạch response text
            response_text = response_text.strip()
            response_text = re.sub(r'\s+', ' ', response_text)  # Loại bỏ khoảng trắng thừa
            
            # Xác định intent name từ action name
            intent_name = action_name.replace('/response', '').replace('action_', '')
            
            responses.append({
                'class_name': class_name,
                'action_name': action_name,
                'intent_name': intent_name,
                'response_text': response_text
            })
            
            print(f"✅ {class_name} -> {intent_name}")
        
        print(f"✅ Đã trích xuất {len(responses)} responses từ actions.py")
        return responses
        
    except Exception as e:
        print(f"❌ Lỗi khi đọc file actions.py: {e}")
        return []

def migrate_responses_to_database(responses):
    """Migrate responses vào database"""
    
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("RASA_DB_NAME", "rasa_data"),
        )
        cursor = conn.cursor()
        
        # Xóa dữ liệu cũ
        cursor.execute("DELETE FROM responses")
        cursor.execute("DELETE FROM utterances")
        print("🗑️ Đã xóa dữ liệu cũ")
        
        # Thêm responses mới
        for response in responses:
            # Thêm vào bảng responses
            insert_response_query = """
            INSERT INTO responses (intent_name, response_text, action_name)
            VALUES (%s, %s, %s)
            """
            cursor.execute(insert_response_query, (
                response['intent_name'],
                response['response_text'],
                response['action_name']
            ))
            
            # Thêm vào bảng utterances (cho domain.yml)
            insert_utterance_query = """
            INSERT INTO utterances (utterance_name, utterance_content)
            VALUES (%s, %s)
            """
            cursor.execute(insert_utterance_query, (
                f"utter_{response['intent_name']}",
                response['response_text']
            ))
        
        conn.commit()
        print(f"✅ Đã migrate {len(responses)} responses vào database")
        
        # Hiển thị thống kê
        cursor.execute("SELECT COUNT(*) FROM responses")
        response_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM utterances")
        utterance_count = cursor.fetchone()[0]
        
        print(f"📊 Thống kê:")
        print(f"   - Responses: {response_count}")
        print(f"   - Utterances: {utterance_count}")
        
    except Error as e:
        print(f"❌ Lỗi MySQL: {e}")
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

def main():
    """Hàm chính"""
    print("🚀 Bắt đầu migrate responses từ actions.py...")
    
    # Trích xuất responses
    responses = extract_responses_from_actions()
    
    if not responses:
        print("❌ Không có responses nào để migrate")
        return
    
    # Hiển thị danh sách responses
    print("\n📋 Danh sách responses:")
    for i, response in enumerate(responses, 1):
        print(f"   {i:2d}. {response['intent_name']} -> {response['action_name']}")
    
    # Migrate vào database
    print(f"\n💾 Migrate {len(responses)} responses vào database...")
    migrate_responses_to_database(responses)
    
    print("\n🎉 Hoàn thành migrate responses!")

if __name__ == "__main__":
    main()
