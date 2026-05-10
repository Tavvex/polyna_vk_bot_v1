import psycopg2
from config import DB_CONFIG, BASE_PATH
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

_conn = None
_cursor = None

def get_connection():
    """Получает подключение к БД (ленивое подключение)"""
    global _conn, _cursor
    
    if _conn is None or _conn.closed:
        try:
            _conn = psycopg2.connect(
                **DB_CONFIG,
                client_encoding='UTF8'
            )
            _conn.autocommit = True
            _cursor = _conn.cursor()
            logger.info("Database connection established")
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            raise
    
    return _conn, _cursor

def init_tables():
    """Инициализирует таблицы из init.sql"""
    try:
        conn, cursor = get_connection()
        with open(f'{BASE_PATH}/database/init.sql', 'r', encoding='utf-8') as f:
            sql = f.read()
            cursor.execute(sql)
        logger.info("Tables initialized successfully")
    except FileNotFoundError:
        logger.warning(f"init.sql not found at {BASE_PATH}/database/init.sql")
    except Exception as e:
        logger.error(f"Error initializing tables: {e}")

def log_user_start(user_id: int):
    try:
        conn, cursor = get_connection()
        cursor.execute(
            'INSERT INTO user_stat (user_id, timestamp) VALUES (%s, NOW())',
            (user_id,)
        )
    except Exception as e:
        logger.error(f"Error logging user start: {e}")

def log_url_click(user_id: int):
    try:
        conn, cursor = get_connection()
        cursor.execute(
            'INSERT INTO url_stats (user_id, timestamp) VALUES (%s, NOW())',
            (user_id,)
        )
    except Exception as e:
        logger.error(f"Error logging url click: {e}")

def log_file_download(user_id: int):
    try:
        conn, cursor = get_connection()
        cursor.execute(
            'INSERT INTO file_stats (user_id, timestamp) VALUES (%s, NOW())',
            (user_id,)
        )
    except Exception as e:
        logger.error(f"Error logging file download: {e}")

def log_vote(user_id: int, answer: str):
    try:
        conn, cursor = get_connection()
        cursor.execute(
            'INSERT INTO user_votes (user_id, answer, timestamp) VALUES (%s, %s, NOW())',
            (user_id, answer)
        )
    except Exception as e:
        logger.error(f"Error logging vote: {e}")

def log_button_click(user_id: int, button_name: str):
    try:
        conn, cursor = get_connection()
        cursor.execute(
            'INSERT INTO button_stats (user_id, button_name, timestamp) VALUES (%s, %s, NOW())',
            (user_id, button_name)
        )
    except Exception as e:
        logger.error(f"Error logging button click: {e}")

def get_all_users():
    try:
        conn, cursor = get_connection()
        cursor.execute('SELECT DISTINCT user_id FROM user_stat')
        return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        logger.error(f"Error getting all users: {e}")
        return []

# Инициализация таблиц
try:
    init_tables()
except Exception as e:
    logger.warning(f"Could not initialize tables: {e}")