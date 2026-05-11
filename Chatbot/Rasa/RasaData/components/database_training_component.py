"""
Custom Rasa Component để load training data trực tiếp từ database
"""
import json
import logging
import os
from typing import Any, Dict, List, Optional, Text

import mysql.connector
import yaml
from mysql.connector import Error

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

logger = logging.getLogger(__name__)


class DatabaseTrainingComponent:
    """Custom component để load training data từ database trong Rasa 3.x"""

    def __init__(self, component_config: Optional[Dict[Text, Any]] = None) -> None:
        self.component_config = component_config or {}

        # Ưu tiên config từ pipeline; fallback sang biến môi trường để không hardcode.
        self.db_host = self.component_config.get(
            "db_host", os.getenv("DB_HOST", "localhost")
        )
        self.db_port = int(
            self.component_config.get("db_port", os.getenv("DB_PORT", "3306"))
        )
        self.db_user = self.component_config.get(
            "db_user", os.getenv("DB_USER", "root")
        )
        self.db_password = self.component_config.get(
            "db_password", os.getenv("DB_PASSWORD", "")
        )
        self.db_name = self.component_config.get(
            "db_name", os.getenv("RASA_DB_NAME", "rasa_data")
        )

        self.db_connection = None

    def _get_db_connection(self):
        """Kết nối database"""
        if not self.db_connection or not self.db_connection.is_connected():
            try:
                self.db_connection = mysql.connector.connect(
                    host=self.db_host,
                    port=self.db_port,
                    user=self.db_user,
                    password=self.db_password,
                    database=self.db_name,
                    charset='utf8mb4'
                )
                logger.info("Kết nối database thành công!")
            except Error as e:
                logger.error(f"Lỗi kết nối database: {e}")
                self.db_connection = None
        return self.db_connection

    def load_nlu_data_from_db(self) -> List[Dict[str, Any]]:
        """Load NLU training data từ database"""
        logger.info("Loading NLU training data từ database...")
        
        connection = self._get_db_connection()
        if not connection:
            logger.error("Không thể kết nối database.")
            return []

        cursor = connection.cursor(dictionary=True)
        training_data = []

        try:
            # Load intents và examples
            query = """
            SELECT i.intent_name, e.example_text, e.entity_data
            FROM intents i 
            JOIN examples e ON i.intent_id = e.intent_id 
            WHERE e.is_active = TRUE
            """
            cursor.execute(query)
            
            for row in cursor.fetchall():
                # Tạo training example
                example = {
                    "text": row["example_text"],
                    "intent": row["intent_name"]
                }
                
                # Parse entity_data nếu có
                entity_data = row.get("entity_data")
                if entity_data:
                    try:
                        entities = json.loads(entity_data)
                        example["entities"] = entities
                    except json.JSONDecodeError:
                        logger.warning(f"Không thể parse entity_data: {entity_data}")
                
                training_data.append(example)

        except Error as e:
            logger.error(f"Lỗi fetch NLU data từ database: {e}")
        finally:
            cursor.close()
        
        logger.info(f"Loaded {len(training_data)} NLU examples từ database.")
        return training_data

    def load_rules_from_db(self) -> List[Dict[str, Any]]:
        """Load Rules từ database"""
        logger.info("Loading Rules từ database...")
        
        connection = self._get_db_connection()
        if not connection:
            logger.error("Không thể kết nối database.")
            return []

        cursor = connection.cursor(dictionary=True)
        rules_data = []

        try:
            query = "SELECT rule_content FROM rules WHERE is_active = TRUE"
            cursor.execute(query)
            
            for row in cursor.fetchall():
                try:
                    rule_content = yaml.safe_load(row["rule_content"])
                    rules_data.append(rule_content)
                except yaml.YAMLError as e:
                    logger.warning(f"Không thể parse rule: {e}")

        except Error as e:
            logger.error(f"Lỗi fetch Rules từ database: {e}")
        finally:
            cursor.close()
        
        logger.info(f"Loaded {len(rules_data)} rules từ database.")
        return rules_data

    def load_stories_from_db(self) -> List[Dict[str, Any]]:
        """Load Stories từ database"""
        logger.info("Loading Stories từ database...")
        
        connection = self._get_db_connection()
        if not connection:
            logger.error("Không thể kết nối database.")
            return []

        cursor = connection.cursor(dictionary=True)
        stories_data = []

        try:
            query = "SELECT story_content FROM stories WHERE is_active = TRUE"
            cursor.execute(query)
            
            for row in cursor.fetchall():
                try:
                    story_content = yaml.safe_load(row["story_content"])
                    stories_data.append(story_content)
                except yaml.YAMLError as e:
                    logger.warning(f"Không thể parse story: {e}")

        except Error as e:
            logger.error(f"Lỗi fetch Stories từ database: {e}")
        finally:
            cursor.close()
        
        logger.info(f"Loaded {len(stories_data)} stories từ database.")
        return stories_data

    def load_all_training_data_from_db(self) -> Dict[str, Any]:
        """Load toàn bộ training data từ database"""
        logger.info("Loading toàn bộ training data từ database...")
        
        # Load từng loại data
        nlu_data = self.load_nlu_data_from_db()
        rules_data = self.load_rules_from_db()
        stories_data = self.load_stories_from_db()
        
        # Tạo structure cho Rasa
        training_data = {
            "version": "3.1",
            "nlu": [],
            "rules": rules_data,
            "stories": stories_data
        }
        
        # Group NLU examples by intent
        intents_dict = {}
        for example in nlu_data:
            intent = example["intent"]
            if intent not in intents_dict:
                intents_dict[intent] = []
            
            # Format example text with entities
            text = example["text"]
            if "entities" in example:
                # Sort entities by start index in reverse
                sorted_entities = sorted(example["entities"], key=lambda x: x['start'], reverse=True)
                for entity in sorted_entities:
                    start = entity['start']
                    end = entity['end']
                    entity_name = entity['entity']
                    text = text[:start] + f"[{text[start:end]}]({entity_name})" + text[end:]
            
            intents_dict[intent].append(f"- {text}")
        
        # Add NLU data to training_data
        for intent_name, examples_list in intents_dict.items():
            training_data["nlu"].append({
                "intent": intent_name,
                "examples": "\n".join(examples_list)
            })
        
        logger.info(f"Loaded complete training data: {len(training_data['nlu'])} intents, {len(rules_data)} rules, {len(stories_data)} stories")
        return training_data

    @classmethod
    def create(cls, component_config: Dict[Text, Any]) -> "DatabaseTrainingComponent":
        return cls(component_config)


def main():
    """Test component"""
    config = {
        'db_host': os.getenv('DB_HOST', 'localhost'),
        'db_port': int(os.getenv('DB_PORT', '3306')),
        'db_user': os.getenv('DB_USER', 'root'),
        'db_password': os.getenv('DB_PASSWORD', ''),
        'db_name': os.getenv('RASA_DB_NAME', 'rasa_data'),
    }
    
    component = DatabaseTrainingComponent(config)
    
    # Test load data
    training_data = component.load_all_training_data_from_db()
    
    print("📊 Training Data Summary:")
    print(f"  - NLU Intents: {len(training_data['nlu'])}")
    print(f"  - Rules: {len(training_data['rules'])}")
    print(f"  - Stories: {len(training_data['stories'])}")
    
    # Count total examples
    total_examples = sum(len(intent['examples'].split('\n')) for intent in training_data['nlu'])
    print(f"  - Total Examples: {total_examples}")


if __name__ == "__main__":
    main()


