"""
Script quản lý database cho Custom NLU Component
"""
import json
import os
from typing import Any, Dict, List

import mysql.connector
from mysql.connector import Error

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass


class DatabaseManager:
    """Quản lý database cho Rasa NLU"""

    def __init__(
        self,
        host=None,
        port=None,
        user=None,
        password=None,
        database=None,
    ):
        host = host or os.getenv('DB_HOST', 'localhost')
        port = int(port or os.getenv('DB_PORT', '3306'))
        user = user or os.getenv('DB_USER', 'root')
        password = password if password is not None else os.getenv('DB_PASSWORD', '')
        database = database or os.getenv('RASA_DB_NAME', 'rasa_data')
        self.config = {
            'host': host,
            'port': port,
            'user': user,
            'password': password,
            'database': database,
            'charset': 'utf8mb4'
        }
    
    def connect(self):
        """Kết nối database"""
        try:
            connection = mysql.connector.connect(**self.config)
            if connection.is_connected():
                print("Kết nối database thành công")
                return connection
        except Error as e:
            print(f"Lỗi kết nối database: {e}")
            return None
    
    def add_intent(self, intent_name: str, description: str = None):
        """Thêm intent mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO intents (intent_name, description) VALUES (%s, %s)"
            cursor.execute(query, (intent_name, description))
            connection.commit()
            print(f"Đã thêm intent: {intent_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm intent: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def add_entity(self, entity_name: str, entity_type: str, description: str = None):
        """Thêm entity mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO entities (entity_name, entity_type, description) VALUES (%s, %s, %s)"
            cursor.execute(query, (entity_name, entity_type, description))
            connection.commit()
            print(f"Đã thêm entity: {entity_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm entity: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def add_entity_value(self, entity_id: int, value_text: str, synonyms: str = None):
        """Thêm entity value"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO entity_values (entity_id, value_text, synonyms) VALUES (%s, %s, %s)"
            cursor.execute(query, (entity_id, value_text, synonyms))
            connection.commit()
            print(f"Đã thêm entity value: {value_text}")
            return True
        except Error as e:
            print(f"Lỗi thêm entity value: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def add_example(self, intent_name: str, example_text: str, entities: List[Dict] = None):
        """Thêm example cho intent"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            
            # Lấy intent_id
            cursor.execute("SELECT intent_id FROM intents WHERE intent_name = %s", (intent_name,))
            result = cursor.fetchone()
            if not result:
                print(f"Không tìm thấy intent: {intent_name}")
                return False
            
            intent_id = result[0]
            
            # Thêm example
            entity_data = json.dumps(entities) if entities else None
            query = "INSERT INTO examples (intent_id, example_text, entity_data) VALUES (%s, %s, %s)"
            cursor.execute(query, (intent_id, example_text, entity_data))
            connection.commit()
            print(f"Đã thêm example: {example_text} cho intent {intent_name}")
            return True
            
        except Error as e:
            print(f"Lỗi thêm example: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def get_intents(self) -> List[Dict]:
        """Lấy danh sách intents"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM intents ORDER BY intent_name")
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy intents: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def get_examples(self, intent_name: str = None) -> List[Dict]:
        """Lấy danh sách examples"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            if intent_name:
                query = """
                SELECT e.*, i.intent_name 
                FROM examples e 
                JOIN intents i ON e.intent_id = i.intent_id 
                WHERE i.intent_name = %s AND e.is_active = TRUE
                ORDER BY e.example_text
                """
                cursor.execute(query, (intent_name,))
            else:
                query = """
                SELECT e.*, i.intent_name 
                FROM examples e 
                JOIN intents i ON e.intent_id = i.intent_id 
                WHERE e.is_active = TRUE
                ORDER BY i.intent_name, e.example_text
                """
                cursor.execute(query)
            
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy examples: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def update_example(self, example_id: int, example_text: str, entities: List[Dict] = None):
        """Cập nhật example"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            entity_data = json.dumps(entities) if entities else None
            query = "UPDATE examples SET example_text = %s, entity_data = %s WHERE example_id = %s"
            cursor.execute(query, (example_text, entity_data, example_id))
            connection.commit()
            print(f"Đã cập nhật example ID: {example_id}")
            return True
        except Error as e:
            print(f"Lỗi cập nhật example: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def delete_example(self, example_id: int):
        """Xóa example (soft delete)"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "UPDATE examples SET is_active = FALSE WHERE example_id = %s"
            cursor.execute(query, (example_id,))
            connection.commit()
            print(f"Đã xóa example ID: {example_id}")
            return True
        except Error as e:
            print(f"Lỗi xóa example: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def import_from_yaml(self, yaml_file_path: str):
        """Import data từ file YAML (nlu.yml)"""
        import yaml
        
        try:
            with open(yaml_file_path, 'r', encoding='utf-8') as file:
                data = yaml.safe_load(file)
            
            for item in data.get('nlu', []):
                if 'intent' in item:
                    intent_name = item['intent']
                    examples = item.get('examples', '')
                    
                    # Thêm intent nếu chưa có
                    self.add_intent(intent_name)
                    
                    # Thêm examples
                    for example in examples.split('\n'):
                        example = example.strip()
                        if example and not example.startswith('-'):
                            # Parse entities nếu có
                            entities = self._parse_entities_from_text(example)
                            self.add_example(intent_name, example, entities)
            
            print(f"Đã import data từ {yaml_file_path}")
            
        except Exception as e:
            print(f"Lỗi import từ YAML: {e}")
    
    def _parse_entities_from_text(self, text: str) -> List[Dict]:
        """Parse entities từ text (format: [entity](value))"""
        import re
        
        entities = []
        pattern = r'\[([^\]]+)\]\(([^)]+)\)'
        
        for match in re.finditer(pattern, text):
            entity_text = match.group(1)
            entity_value = match.group(2)
            start = match.start()
            end = match.end()
            
            entities.append({
                'start': start,
                'end': end,
                'value': entity_value,
                'entity': entity_text
            })
        
        return entities


def main():
    """Demo sử dụng DatabaseManager"""
    
    db = DatabaseManager()
    
    # Thêm intents và examples
    db.add_intent('ptit_info', 'Thông tin về PTIT')
    db.add_example('ptit_info', 'PTIT thành lập năm nào?')
    db.add_example('ptit_info', 'Trường PTIT ở đâu?')
    db.add_example('ptit_info', 'PTIT có bao nhiêu sinh viên?')
    
    db.add_intent('ptit_admission', 'Tuyển sinh PTIT')
    db.add_example('ptit_admission', 'Cách đăng ký học tại PTIT')
    db.add_example('ptit_admission', 'Điều kiện tuyển sinh')
    
    # Lấy danh sách intents
    intents = db.get_intents()
    print("Danh sách intents:")
    for intent in intents:
        print(f"- {intent['intent_name']}: {intent['description']}")
    
    # Lấy examples của một intent
    examples = db.get_examples('ptit_info')
    print(f"\nExamples của intent 'ptit_info':")
    for example in examples:
        print(f"- {example['example_text']}")


def add_rule(self, rule_name: str, rule_content: str):
        """Thêm rule mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO rules (rule_name, rule_content) VALUES (%s, %s)"
            cursor.execute(query, (rule_name, rule_content))
            connection.commit()
            print(f"Đã thêm rule: {rule_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm rule: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
def add_story(self, story_name: str, story_content: str):
        """Thêm story mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO stories (story_name, story_content) VALUES (%s, %s)"
            cursor.execute(query, (story_name, story_content))
            connection.commit()
            print(f"Đã thêm story: {story_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm story: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
def get_rules(self) -> List[Dict]:
        """Lấy danh sách rules"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM rules WHERE is_active = TRUE ORDER BY rule_name")
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy rules: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
def get_stories(self) -> List[Dict]:
        """Lấy danh sách stories"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM stories WHERE is_active = TRUE ORDER BY story_name")
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy stories: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()


if __name__ == "__main__":
    main()
