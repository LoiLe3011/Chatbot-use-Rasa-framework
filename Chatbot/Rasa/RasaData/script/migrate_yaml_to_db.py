"""
Script migration từ file YAML sang Database
"""
import os

import yaml

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

from database_manager import DatabaseManager


def migrate_yaml_to_db(yaml_file_path: str, db_config: dict):
    """Migration từ nlu.yml sang database"""
    
    print(f"Bắt đầu migration từ {yaml_file_path}...")
    
    # Khởi tạo database manager
    db = DatabaseManager(**db_config)
    
    try:
        with open(yaml_file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
        
        nlu_data = data.get('nlu', [])
        print(f"Tìm thấy {len(nlu_data)} intents trong file YAML")
        
        for item in nlu_data:
            if 'intent' in item:
                intent_name = item['intent']
                examples_text = item.get('examples', '')
                
                print(f"Processing intent: {intent_name}")
                
                # Thêm intent
                db.add_intent(intent_name, f"Migrated from YAML")
                
                # Parse examples - sửa logic parse
                examples = []
                if examples_text:
                    for line in examples_text.split('\n'):
                        line = line.strip()
                        if line and line.startswith('- '):
                            # Loại bỏ ký tự '-' ở đầu và khoảng trắng
                            example_text = line[2:].strip()
                            
                            # Parse entities nếu có
                            entities = parse_entities_from_line(example_text)
                            
                            # Thêm example
                            db.add_example(intent_name, example_text, entities)
                            examples.append(example_text)
                
                print(f"  - Đã thêm {len(examples)} examples")
        
        print("Migration hoàn thành!")
        
    except Exception as e:
        print(f"Lỗi migration: {e}")


def parse_entities_from_line(line: str):
    """Parse entities từ line text"""
    import re
    
    entities = []
    pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    
    for match in re.finditer(pattern, line):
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
    """Main function"""
    
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '3306')),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'database': os.getenv('RASA_DB_NAME', 'rasa_data'),
    }
    
    # Đường dẫn file nlu.yml
    yaml_file = '../data/nlu.yml'
    
    if os.path.exists(yaml_file):
        migrate_yaml_to_db(yaml_file, db_config)
    else:
        print(f"Không tìm thấy file {yaml_file}")


if __name__ == "__main__":
    main()
