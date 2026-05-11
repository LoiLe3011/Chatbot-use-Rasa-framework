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
    
    # ===== RESPONSES MANAGEMENT =====
    
    def add_response(self, intent_name: str, response_text: str, action_name: str = None):
        """Thêm response mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO responses (intent_name, response_text, action_name) VALUES (%s, %s, %s)"
            cursor.execute(query, (intent_name, response_text, action_name))
            connection.commit()
            print(f"Đã thêm response cho intent: {intent_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm response: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def get_responses(self, intent_name: str = None):
        """Lấy responses - có thể filter theo intent"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            if intent_name:
                query = "SELECT * FROM responses WHERE intent_name = %s AND is_active = 1"
                cursor.execute(query, (intent_name,))
            else:
                query = "SELECT * FROM responses WHERE is_active = 1"
                cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy responses: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def update_response(self, response_id: int, response_text: str = None, action_name: str = None):
        """Cập nhật response"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            updates = []
            params = []
            
            if response_text:
                updates.append("response_text = %s")
                params.append(response_text)
            if action_name:
                updates.append("action_name = %s")
                params.append(action_name)
            
            if not updates:
                return False
            
            params.append(response_id)
            query = f"UPDATE responses SET {', '.join(updates)} WHERE id = %s"
            cursor.execute(query, params)
            connection.commit()
            print(f"Đã cập nhật response ID: {response_id}")
            return True
        except Error as e:
            print(f"Lỗi cập nhật response: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def delete_response(self, response_id: int):
        """Xóa response (soft delete)"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "UPDATE responses SET is_active = 0 WHERE id = %s"
            cursor.execute(query, (response_id,))
            connection.commit()
            print(f"Đã xóa response ID: {response_id}")
            return True
        except Error as e:
            print(f"Lỗi xóa response: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    # ===== UTTERANCES MANAGEMENT =====
    
    def add_utterance(self, utterance_name: str, utterance_content: str):
        """Thêm utterance mới"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "INSERT INTO utterances (utterance_name, utterance_content) VALUES (%s, %s)"
            cursor.execute(query, (utterance_name, utterance_content))
            connection.commit()
            print(f"Đã thêm utterance: {utterance_name}")
            return True
        except Error as e:
            print(f"Lỗi thêm utterance: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def get_utterances(self, utterance_name: str = None):
        """Lấy utterances - có thể filter theo tên"""
        connection = self.connect()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            if utterance_name:
                query = "SELECT * FROM utterances WHERE utterance_name = %s AND is_active = 1"
                cursor.execute(query, (utterance_name,))
            else:
                query = "SELECT * FROM utterances WHERE is_active = 1"
                cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy utterances: {e}")
            return []
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def update_utterance(self, utterance_id: int, utterance_content: str = None):
        """Cập nhật utterance"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            if utterance_content:
                query = "UPDATE utterances SET utterance_content = %s WHERE utterance_id = %s"
                cursor.execute(query, (utterance_content, utterance_id))
                connection.commit()
                print(f"Đã cập nhật utterance ID: {utterance_id}")
                return True
            return False
        except Error as e:
            print(f"Lỗi cập nhật utterance: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def delete_utterance(self, utterance_id: int):
        """Xóa utterance (soft delete)"""
        connection = self.connect()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            query = "UPDATE utterances SET is_active = 0 WHERE utterance_id = %s"
            cursor.execute(query, (utterance_id,))
            connection.commit()
            print(f"Đã xóa utterance ID: {utterance_id}")
            return True
        except Error as e:
            print(f"Lỗi xóa utterance: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()


def main():
    """Demo sử dụng DatabaseManager"""
    
    db = DatabaseManager()
    
    # Test các methods
    print("Testing DatabaseManager...")
    
    # Lấy danh sách intents
    intents = db.get_intents()
    print(f"Found {len(intents)} intents")
    
    # Lấy danh sách rules
    rules = db.get_rules()
    print(f"Found {len(rules)} rules")
    
    # Lấy danh sách stories
    stories = db.get_stories()
    print(f"Found {len(stories)} stories")
    
    # Lấy danh sách responses
    responses = db.get_responses()
    print(f"Found {len(responses)} responses")
    
    # Lấy danh sách utterances
    utterances = db.get_utterances()
    print(f"Found {len(utterances)} utterances")


if __name__ == "__main__":
    main()
