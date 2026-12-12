import shutil
from datetime import datetime

try:
    backup_name = f"backup_{datetime.now().strftime('%Y-%m-%d')}.zip"
    shutil.make_archive(backup_name.replace('.zip', ''), 'zip', '.')
    print(f"Резервная копия создана: {backup_name}")
except Exception as e:
    print(f"Ошибка: {e}")
