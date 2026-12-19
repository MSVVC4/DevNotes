"""Локальный запуск DevNotes. Достаточно Python и сервера PostgreSQL."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv


ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
DEPS = BACKEND / "requirements.txt"


def install():
    if not PYTHON.is_file():
        print("Создаю окружение Python в .venv ...", flush=True)
        venv.create(VENV, with_pip=True)
    marker = VENV / "installed.txt"
    if not marker.exists() or marker.read_bytes() != DEPS.read_bytes():
        print("Устанавливаю зависимости. Для первой установки нужен интернет.", flush=True)
        subprocess.run([str(PYTHON), "-m", "pip", "install", "--disable-pip-version-check",
                        "-r", str(DEPS)], cwd=BACKEND, check=True)
        marker.write_bytes(DEPS.read_bytes())


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pg-port", type=int, default=5432, help="Порт PostgreSQL при первой настройке")
    parser.add_argument("--setup-only", action="store_true", help="Подготовить базу без запуска сайта")
    args = parser.parse_args()
    if not (3, 11) <= sys.version_info[:2] <= (3, 14):
        parser.error("Используйте Python 3.11–3.14. Рекомендуется Python 3.12.")
    if not 1 <= args.pg_port <= 65535:
        parser.error("Неверный порт PostgreSQL.")
    if not (ROOT / 'frontend' / 'dist' / 'index.html').is_file():
        sys.exit("Нет сборки Vue. Выполните npm ci и npm run build в папке frontend.")
    install()
    command = [str(PYTHON), "bootstrap.py", str(args.pg_port)]
    if args.setup_only:
        command.append("--setup-only")
    return subprocess.call(command, cwd=BACKEND)


if __name__ == "__main__":
    try:
        sys.exit(run())
    except KeyboardInterrupt:
        pass
    except subprocess.CalledProcessError:
        sys.exit("Не удалось установить зависимости. Проверьте версию Python и соединение с интернетом.")
