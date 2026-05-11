"""
Script để populate bảng entities và entity_values từ entity_data trong examples
"""
from database_manager import DatabaseManager
import json


def populate_entities_from_examples():
    """Populate bảng entities và entity_values từ entity_data trong examples"""
    
    db = DatabaseManager()
    
    # Lấy tất cả examples có entity_data
    examples = db.get_examples()
    
    entities_dict = {}  # {entity_name: entity_type}
    entity_values_dict = {}  # {entity_name: {value_text: synonyms}}
    
    print("Đang phân tích entity_data từ examples...")
    
    for example in examples:
        entity_data = example.get('entity_data')
        if entity_data:
            try:
                entities = json.loads(entity_data)
                for entity in entities:
                    entity_name = entity.get('entity')
                    entity_value = entity.get('value')
                    
                    if entity_name and entity_value:
                        # Thêm vào entities_dict
                        if entity_name not in entities_dict:
                            entities_dict[entity_name] = 'CUSTOM'  # Default type
                        
                        # Thêm vào entity_values_dict
                        if entity_name not in entity_values_dict:
                            entity_values_dict[entity_name] = {}
                        
                        if entity_value not in entity_values_dict[entity_name]:
                            entity_values_dict[entity_name][entity_value] = []
            except json.JSONDecodeError:
                print(f"Lỗi parse JSON cho example: {example.get('example_text', 'Unknown')}")
                continue

    print(f"Tìm thấy {len(entities_dict)} entities:")
    for entity_name, entity_type in entities_dict.items():
        print(f"  - {entity_name} ({entity_type})")
    
    # Thêm vào bảng entities
    print("\nĐang thêm vào bảng entities...")
    for entity_name, entity_type in entities_dict.items():
        db.add_entity(entity_name, entity_type, f"Auto-generated from examples")
    
    # Thêm vào bảng entity_values
    print("\nĐang thêm vào bảng entity_values...")
    for entity_name, values in entity_values_dict.items():
        # Lấy entity_id
        connection = db.connect()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT entity_id FROM entities WHERE entity_name = %s", (entity_name,))
                result = cursor.fetchone()
                if result:
                    entity_id = result[0]
                    
                    for value_text, synonyms in values.items():
                        synonyms_json = json.dumps(synonyms) if synonyms else None
                        db.add_entity_value(entity_id, value_text, synonyms_json)
                        print(f"  - Thêm value: {value_text} cho entity {entity_name}")
                
            except Exception as e:
                print(f"Lỗi thêm entity_value: {e}")
            finally:
                if connection.is_connected():
                    cursor.close()
                    connection.close()
    
    print("Hoàn thành populate entities và entity_values!")


def main():
    populate_entities_from_examples()


if __name__ == "__main__":
    main()
