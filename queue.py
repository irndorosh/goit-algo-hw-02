import collections
import time
import random

queue = collections.deque()
request_id_counter = 1


def generate_request():
    global request_id_counter
    request_name = f"Заявка №{request_id_counter}"
    print(f"📥 {request_name} створена та додана до черги.")
    queue.append(request_name)
    request_id_counter += 1


def process_request():
    if queue:
        current_request = queue.popleft()
        time.sleep(0.5)
        print(f"✅ {current_request} успішно оброблена.")
    else:
        print("ℹ️ Черга порожня. Немає заявок для обробки.")


def main():
    print("🚀 Сервісний центр розпочав роботу. (Натисніть Ctrl+C для зупинки)")

    try:
        while True:
            for _ in range(random.randint(0, 2)):
                generate_request()

            process_request()

            print("-" * 30)
            time.sleep(1.5)

    except KeyboardInterrupt:
        print("\n🛑 Роботу сервісного центру завершено користувачем.")


if __name__ == "__main__":
    main()
