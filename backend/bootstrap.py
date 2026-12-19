"""First run: provision a local database, or use the supplied backend/.env."""
import getpass
import os
from pathlib import Path
import secrets
import sys

import psycopg
from psycopg import sql
from dotenv import dotenv_values

BASE = Path(__file__).resolve().parent
ENV = BASE / ".env"
DUMP = BASE.parent / "database" / "devnotes.sql"
HOST = "127.0.0.1"


def create_local(port):
    """The postgres password is used only for provisioning, never written to .env."""
    print(f"Локальный PostgreSQL на {HOST}:{port}. Будут созданы отдельная база и роль DevNotes.")
    master = getpass.getpass("Пароль пользователя postgres (ввод скрыт): ")
    with psycopg.connect(host=HOST, port=port, dbname="postgres", user="postgres",
                         password=master, connect_timeout=5, autocommit=True) as db:
        del master
        name = "devnotes"
        role = "devnotes_app"
        # Never take ownership of an existing database or change a role's password.
        if db.execute("SELECT EXISTS (SELECT FROM pg_database WHERE datname = %s) "
                      "OR EXISTS (SELECT FROM pg_roles WHERE rolname = %s)", (name, role)).fetchone()[0]:
            suffix = secrets.token_hex(4)
            name += "_" + suffix
            role += "_" + suffix
            print(f"Имя занято. Создаю отдельную базу {name} и роль {role}.")
        password = secrets.token_urlsafe(32)
        key = secrets.token_urlsafe(52)
        config = (f"POSTGRES_HOST={HOST}\nPOSTGRES_PORT={port}\nPOSTGRES_DB={name}\n"
                  f"POSTGRES_USER={role}\nPOSTGRES_PASSWORD={password}\n"
                  f"DJANGO_SECRET_KEY={key}\nDJANGO_DEBUG=1\n")
        # Reserve the local config name before touching PostgreSQL.
        fd = os.open(ENV, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as env_file:
                env_file.write(config)
            db.execute(sql.SQL("CREATE ROLE {} LOGIN PASSWORD {} NOSUPERUSER NOCREATEDB NOCREATEROLE")
                       .format(sql.Identifier(role), sql.Literal(password)))
        except Exception:
            ENV.unlink(missing_ok=True)
            raise
        db.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0 ENCODING 'UTF8'")
                   .format(sql.Identifier(name), sql.Identifier(role)))
        print("Настройки сохранены в backend/.env. Пароль postgres не сохраняется.")


def prepare_database(cfg):
    name = cfg['POSTGRES_DB']
    if name in {'postgres', 'template0', 'template1'}:
        sys.exit("Укажите отдельную базу для DevNotes в backend/.env.")
    with psycopg.connect(host=cfg['POSTGRES_HOST'], port=cfg['POSTGRES_PORT'],
                         dbname=name, user=cfg['POSTGRES_USER'],
                         password=cfg['POSTGRES_PASSWORD'], connect_timeout=5) as conn:
        # Serialize first-time restoration, including simultaneous double clicks.
        conn.execute("SELECT pg_advisory_xact_lock(1962120331)")
        tables = {r[0] for r in conn.execute(
            "SELECT tablename FROM pg_tables WHERE schemaname='public'")}
        if not tables:
            if not DUMP.is_file():
                sys.exit("Нет database/devnotes.sql. Для чистого проекта используйте manage.py migrate.")
            print("Восстанавливаю данные DevNotes в пустой базе ...")
            conn.execute(DUMP.read_bytes().decode("utf-8"), prepare=False)
        elif not {'django_migrations', 'authentication_user', 'posts_post',
                  'posts_category', 'posts_vote', 'posts_postviews'}.issubset(tables):
            sys.exit("В базе уже есть другие таблицы. Восстановление отменено. Укажите пустую базу.")
        else:
            print("Использую существующую базу DevNotes без повторной загрузки данных.")


def main(port, setup_only):
    if not ENV.exists():
        create_local(port)
    cfg = dotenv_values(ENV, interpolate=False, encoding='utf-8-sig')
    keys = ('POSTGRES_DB', 'POSTGRES_USER', 'POSTGRES_PASSWORD', 'POSTGRES_HOST',
            'POSTGRES_PORT', 'DJANGO_SECRET_KEY')
    if not all(cfg.get(k) for k in keys):
        sys.exit("Проверьте обязательные поля backend/.env по образцу .env.example.")
    for key in (*keys, 'DJANGO_DEBUG'):
        os.environ[key] = cfg.get(key) or '1'
    prepare_database(cfg)
    os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
    import django
    django.setup()
    from django.core.management import call_command
    from django.db import connection
    from apps.posts.models import Category, Post, PostViews

    call_command('migrate', interactive=False, verbosity=0)
    call_command('check')
    print(f"PostgreSQL {connection.pg_version // 10000}, база {cfg['POSTGRES_DB']}. "
          f"Категорий: {Category.objects.count()}, статей: {Post.objects.count()}, "
          f"записей просмотров: {PostViews.objects.count()}.")
    if not setup_only:
        print("Сайт         http://127.0.0.1:8000/\nАдминистратор http://127.0.0.1:8000/admin/", flush=True)
        call_command("runserver", "127.0.0.1:8000", use_reloader=False)


if __name__ == '__main__':
    try:
        main(int(sys.argv[1]) if len(sys.argv)>1 else 5432, '--setup-only' in sys.argv)
    except psycopg.Error as error:
        print("Не удалось подготовить PostgreSQL. Проверьте службу, порт и пароль.", file=sys.stderr)
        sys.exit(error.diag.message_primary or str(error).splitlines()[0])
    except KeyboardInterrupt:
        pass
