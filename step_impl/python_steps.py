from getgauge.python import step, before_suite, after_suite
import requests
import os
import time

BASE_URL = os.getenv('APP_URL', 'http://localhost:8000')
task_ids = []
current_task_id = None
retrieved_task = None
tasks_list = None

@before_suite
def setup():
    for _ in range(10):
        try:
            requests.get(f"{BASE_URL}/docs")
            break
        except:
            time.sleep(1)

@after_suite
def teardown():
    for task_id in task_ids:
        requests.delete(f"{BASE_URL}/tasks/{task_id}")

@step("Создать задачу с названием <title> и описанием <description> со статусом <status>")
def create_task(title, description, status):
    global current_task_id
    response = requests.post(f"{BASE_URL}/tasks/", json={"title": title, "description": description, "status": status})
    assert response.status_code == 200, f"Failed to create task: {response.text}"
    current_task_id = response.json()["id"]
    task_ids.append(current_task_id)

@step("Проверить, что задача успешно создана с названием <title> описанием <description> статусом <status>")
def verify_task_created(title, description, status):
    response = requests.get(f"{BASE_URL}/tasks/{current_task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == title
    assert data["description"] == description
    assert data["status"] == status

@step("Получить задачу по ID")
def get_task_by_id():
    global retrieved_task
    response = requests.get(f"{BASE_URL}/tasks/{current_task_id}")
    assert response.status_code == 200
    retrieved_task = response.json()

@step("Проверить, что полученная задача соответствует названию <title> описанию <description> статусу <status>")
def verify_retrieved_task(title, description, status):
    assert retrieved_task["title"] == title
    assert retrieved_task["description"] == description
    assert retrieved_task["status"] == status

@step("Получить список задач")
def get_tasks_list():
    global tasks_list
    response = requests.get(f"{BASE_URL}/tasks/")
    assert response.status_code == 200
    tasks_list = response.json()

@step("Проверить, что список содержит не менее <count> задач")
def verify_tasks_count(count):
    assert len(tasks_list) >= int(count)

@step("Обновить задачу с названием <title> и описанием <description> со статусом <status>")
def update_task(title, description, status):
    response = requests.put(f"{BASE_URL}/tasks/{current_task_id}", json={"title": title, "description": description, "status": status})
    assert response.status_code == 200

@step("Проверить, что задача обновлена с названием <title> описанием <description> статусом <status>")
def verify_task_updated(title, description, status):
    response = requests.get(f"{BASE_URL}/tasks/{current_task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == title
    assert data["description"] == description
    assert data["status"] == status

@step("Удалить задачу по ID")
def delete_task():
    response = requests.delete(f"{BASE_URL}/tasks/{current_task_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted"

@step("Проверить, что задача удалена")
def verify_task_deleted():
    response = requests.get(f"{BASE_URL}/tasks/{current_task_id}")
    assert response.status_code == 404