"""Анализ логов: Из текстового файла с логами (строки вида [IP] 
[STATUS]) извлечь уникальные IP-адреса и подсчитать количество 
запросов (статус 200) от каждого. Использовать множества и словари."""

def analyze_logs(log_file: str) -> dict:
    """Функция для анализа логов и подсчета уникальных IP-адресов с количеством запросов."""
    unique_ips = set()
    status_count = {}

    with open(log_file, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) != 2:
                continue  # Пропускаем некорректные строки

            ip = parts[0].strip('[]')
            status = parts[1].strip('[]')

            unique_ips.add(ip)
            if status == '200':
                status_count[ip] = status_count.get(ip, 0) + 1

    return {'unique_ips': unique_ips, 'status_200_count': status_count}


# Пример использования (с обработкой ошибок)
if __name__ == "__main__":
    try:
        result = analyze_logs("logs.txt")
        print("Уникальные IP:", result['unique_ips'])
        print("Запросы со статусом 200:", result['status_200_count'])
    except FileNotFoundError:
        print("Ошибка: файл logs.txt не найден")
