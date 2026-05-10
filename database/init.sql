-- Таблица для статистики запусков бота
CREATE TABLE IF NOT EXISTS user_stat (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Таблица для статистики переходов по ссылке "Библиотека карт"
CREATE TABLE IF NOT EXISTS url_stats (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Таблица для статистики скачиваний программы ДОД
CREATE TABLE IF NOT EXISTS file_stats (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Таблица для голосований в опросе
CREATE TABLE IF NOT EXISTS user_votes (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    answer TEXT,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Таблица для статистики нажатий на кнопки
CREATE TABLE IF NOT EXISTS button_stats (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    button_name TEXT,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Индексы для оптимизации
CREATE INDEX IF NOT EXISTS idx_user_stat_user_id ON user_stat(user_id);
CREATE INDEX IF NOT EXISTS idx_user_stat_timestamp ON user_stat(timestamp);
CREATE INDEX IF NOT EXISTS idx_url_stats_user_id ON url_stats(user_id);
CREATE INDEX IF NOT EXISTS idx_file_stats_user_id ON file_stats(user_id);
CREATE INDEX IF NOT EXISTS idx_button_stats_user_id ON button_stats(user_id);