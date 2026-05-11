"""
Script để migrate Rules và Stories từ file YAML sang database
"""
import os

import yaml

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

from database_manager_fixed import DatabaseManager


def migrate_rules_to_db(rules_file_path: str, db_config: dict):
    """Migration rules từ rules.yml sang database"""
    
    print(f"Bắt đầu migration rules từ {rules_file_path}...")
    
    # Khởi tạo database manager
    db = DatabaseManager(**db_config)
    
    try:
        with open(rules_file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
        
        rules_data = data.get('rules', [])
        print(f"Tìm thấy {len(rules_data)} rules trong file YAML")
        
        for rule in rules_data:
            rule_name = rule.get('rule', 'unnamed_rule')
            rule_content = yaml.dump(rule, allow_unicode=True, default_flow_style=False)
            
            print(f"Processing rule: {rule_name}")
            
            # Thêm rule vào database
            db.add_rule(rule_name, rule_content)
        
        print("Migration rules hoàn thành!")
        
    except Exception as e:
        print(f"Lỗi migration rules: {e}")


def migrate_stories_to_db(stories_file_path: str, db_config: dict):
    """Migration stories từ stories.yml sang database"""
    
    print(f"Bắt đầu migration stories từ {stories_file_path}...")
    
    # Khởi tạo database manager
    db = DatabaseManager(**db_config)
    
    try:
        with open(stories_file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
        
        stories_data = data.get('stories', [])
        print(f"Tìm thấy {len(stories_data)} stories trong file YAML")
        
        for story in stories_data:
            story_name = story.get('story', 'unnamed_story')
            story_content = yaml.dump(story, allow_unicode=True, default_flow_style=False)
            
            print(f"Processing story: {story_name}")
            
            # Thêm story vào database
            db.add_story(story_name, story_content)
        
        print("Migration stories hoàn thành!")
        
    except Exception as e:
        print(f"Lỗi migration stories: {e}")


def main():
    """Main function"""
    
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '3306')),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'database': os.getenv('RASA_DB_NAME', 'rasa_data'),
    }
    
    # Đường dẫn file YAML
    rules_file = '../data/rules.yml'
    stories_file = '../data/stories.yml'
    
    # Migration rules
    if os.path.exists(rules_file):
        migrate_rules_to_db(rules_file, db_config)
    else:
        print(f"Không tìm thấy file {rules_file}")
    
    # Migration stories
    if os.path.exists(stories_file):
        migrate_stories_to_db(stories_file, db_config)
    else:
        print(f"Không tìm thấy file {stories_file}")


if __name__ == "__main__":
    main()
