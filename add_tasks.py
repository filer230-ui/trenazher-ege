import json
import re
import os

def parse_raw_tasks(file_path):
    if not os.path.exists(file_path):
        return []
        
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    tasks_blocks = content.split('---TASK---')[1:]
    new_tasks = []

    valid_keys = "ID|EGE|TITLE|DIFFICULTY|METHOD|TASK_IMAGES|TEXT|ANSWER|SOLUTION"

    for block in tasks_blocks:
                # Удаляем ---END--- и всё, что идет после него
        block = re.sub(r'---END---.*', '', block, flags=re.DOTALL)
        fields = re.split(r'\n(?=(?:' + valid_keys + r'):)', block.strip())
        
        task_data = {
            "id": 0, "egeNumber": 0, "title": "", "difficulty": "",
            "solveMethod": "analytic", "imageUrls": [], "text": "", "answer": "", "solution": ""
        }

        for field in fields:
            if not field.strip(): continue
            parts = field.split(':', 1)
            if len(parts) < 2: continue
            
            key = parts[0].strip()
            value = parts[1].strip()

            if key == "ID": task_data["id"] = int(value)
            elif key == "EGE": task_data["egeNumber"] = int(value)
            elif key == "TITLE": task_data["title"] = value
            elif key == "DIFFICULTY": task_data["difficulty"] = value
            elif key == "METHOD": task_data["solveMethod"] = value
            elif key == "TASK_IMAGES": task_data["imageUrls"] = [f"images/{img.strip()}" for img in value.split(',')] if value else []
            elif key == "TEXT": task_data["text"] = value
            elif key == "ANSWER": task_data["answer"] = value
            elif key == "SOLUTION": task_data["solution"] = value

        new_tasks.append(task_data)

    return new_tasks

def main():
    try:
        new_tasks = parse_raw_tasks('raw_tasks.txt')
        if not new_tasks:
            print("Файл raw_tasks.txt пуст.")
            return
            
        json_path = 'src/data/tasks.json'
        with open(json_path, 'r', encoding='utf-8') as f:
            current_tasks = json.load(f)

        existing_ids = {t['id'] for t in current_tasks}
        added_count = 0

        for task in new_tasks:
            if task['id'] in existing_ids:
                print(f"Задача с ID {task['id']} уже есть. Пропускаем.")
            else:
                current_tasks.append(task)
                added_count += 1
                print(f"Добавлена задача: {task['title']} (ID: {task['id']})")

        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(current_tasks, f, ensure_ascii=False, indent=2)

        # ОЧИЩАЕМ RAW_TASKS.TXT ПОСЛЕ УСПЕШНОГО ДОБАВЛЕНИЯ
        with open('raw_tasks.txt', 'w', encoding='utf-8') as f:
            f.write('')

        print(f"\nГотово! Добавлено {added_count} задач. Файл raw_tasks.txt очищен.")

    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()