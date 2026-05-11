"""
Database Trainer - Train Rasa model trực tiếp từ database
Không tạo file tạm thời, train hoàn toàn từ database
"""
import json
import os
import tempfile
from typing import Any, Dict

import yaml

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

from script.database_manager_fixed import DatabaseManager


class DatabaseTrainerV2:
    """Trainer để train Rasa model trực tiếp từ database"""
    
    def __init__(self, db_config: Dict[str, Any]):
        self.db_config = db_config
        self.db = DatabaseManager(**db_config)
    
    def create_training_data_from_db(self) -> Dict[str, Any]:
        """Tạo training data structure trực tiếp từ database"""
        
        print("📊 Loading training data từ database...")
        
        # 1. Load NLU data
        examples = self.db.get_examples()
        print(f"✅ Loaded {len(examples)} NLU examples")
        
        # Group examples by intent
        intents_data = {}
        for ex in examples:
            intent_name = ex['intent_name']
            if intent_name not in intents_data:
                intents_data[intent_name] = []
            
            # Reconstruct example text with entities
            text = ex['example_text']
            entities = ex['entity_data']
            
            if entities:
                try:
                    entities = json.loads(entities) if isinstance(entities, str) else entities
                    
                    # Sort entities by start index in reverse to avoid issues when replacing
                    sorted_entities = sorted(entities, key=lambda x: x['start'], reverse=True)
                    for entity in sorted_entities:
                        start = entity['start']
                        end = entity['end']
                        value = entity['value']
                        entity_name = entity['entity']
                        
                        # Replace original text with Rasa entity format [text](entity)
                        text = text[:start] + f"[{text[start:end]}]({entity_name})" + text[end:]
                except (json.JSONDecodeError, TypeError, KeyError):
                    pass
            
            intents_data[intent_name].append({"text": text})
        
        # 2. Load Rules data
        rules = self.db.get_rules()
        print(f"✅ Loaded {len(rules)} rules")
        
        rules_data = []
        for rule in rules:
            try:
                rule_content = yaml.safe_load(rule['rule_content'])
                rules_data.append(rule_content)
            except yaml.YAMLError:
                print(f"⚠️ Warning: Could not parse rule: {rule['rule_name']}")
        
        # 3. Load Stories data
        stories = self.db.get_stories()
        print(f"✅ Loaded {len(stories)} stories")
        
        stories_data = []
        for story in stories:
            try:
                story_content = yaml.safe_load(story['story_content'])
                stories_data.append(story_content)
            except yaml.YAMLError:
                print(f"⚠️ Warning: Could not parse story: {story['story_name']}")
        
        # 4. Create complete training data structure
        training_data = {
            "version": "3.1",
            "nlu": [],
            "rules": rules_data,
            "stories": stories_data
        }
        
        # Add NLU data
        for intent_name, examples_list in intents_data.items():
            training_data["nlu"].append({
                "intent": intent_name,
                "examples": "\n".join([f"- {ex['text']}" for ex in examples_list])
            })
        
        return training_data
    
    def train_model_from_db(self, output_dir: str = "models") -> str:
        """Train model trực tiếp từ database"""
        
        print("🚀 Training Rasa model trực tiếp từ database...")
        
        # Tạo training data từ database
        training_data = self.create_training_data_from_db()
        
        # Tạo file tạm thời duy nhất chứa toàn bộ data
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.yml', delete=False, encoding='utf-8')
        yaml.dump(training_data, temp_file, allow_unicode=True, default_flow_style=False, sort_keys=False)
        temp_file.close()
        
        try:
            # Train model
            print("🎯 Training model...")
            cmd = f"rasa train --data {temp_file.name} --out {output_dir}"
            result = os.system(cmd)
            
            if result == 0:
                print("✅ Training completed successfully!")
                return f"{output_dir}/model.tar.gz"
            else:
                print("❌ Training failed!")
                return None
                
        finally:
            # Xóa file tạm thời
            os.unlink(temp_file.name)
            print("🗑️ Cleaned up temporary file")
    
    def retrain_with_new_data(self, output_dir: str = "models") -> str:
        """Retrain model khi có data mới trong database"""
        print("🔄 Retraining với data mới từ database...")
        return self.train_model_from_db(output_dir)
    
    def get_training_stats(self) -> Dict[str, int]:
        """Lấy thống kê training data từ database"""
        examples = self.db.get_examples()
        rules = self.db.get_rules()
        stories = self.db.get_stories()
        
        # Count intents
        intents = set()
        for ex in examples:
            intents.add(ex['intent_name'])
        
        return {
            "intents": len(intents),
            "examples": len(examples),
            "rules": len(rules),
            "stories": len(stories)
        }


def main():
    """Demo sử dụng DatabaseTrainerV2"""
    
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '3306')),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'database': os.getenv('RASA_DB_NAME', 'rasa_data'),
    }
    
    # Tạo trainer
    trainer = DatabaseTrainerV2(db_config)
    
    # Hiển thị thống kê
    stats = trainer.get_training_stats()
    print("📊 Training Data Statistics:")
    print(f"  - Intents: {stats['intents']}")
    print(f"  - Examples: {stats['examples']}")
    print(f"  - Rules: {stats['rules']}")
    print(f"  - Stories: {stats['stories']}")
    
    # Train model
    model_path = trainer.train_model_from_db()
    
    if model_path:
        print(f"🎉 Model saved to: {model_path}")
        
        # Test retrain
        print("\n🔄 Testing retrain...")
        new_model_path = trainer.retrain_with_new_data("models_new")
        if new_model_path:
            print(f"🎉 New model saved to: {new_model_path}")


if __name__ == "__main__":
    main()


