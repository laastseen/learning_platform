PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS user_answers;
DROP TABLE IF EXISTS question_options;
DROP TABLE IF EXISTS test_questions;
DROP TABLE IF EXISTS coding_challenges;
DROP TABLE IF EXISTS test_results;
DROP TABLE IF EXISTS learning_progress;
DROP TABLE IF EXISTS user_achievements;
DROP TABLE IF EXISTS user_avatars;
DROP TABLE IF EXISTS admins;
DROP TABLE IF EXISTS articles;
DROP TABLE IF EXISTS tests;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS achievements;
DROP TABLE IF EXISTS question_types;
DROP TABLE IF EXISTS progress_types;
DROP TABLE IF EXISTS difficulty_levels;
DROP TABLE IF EXISTS categories;

PRAGMA foreign_keys = ON;

CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TEXT DEFAULT (datetime('now')),
    last_login TEXT,
    is_active INTEGER DEFAULT 1
);

CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE difficulty_levels (
    level_id INTEGER PRIMARY KEY AUTOINCREMENT,
    level_name TEXT NOT NULL,
    level_value INTEGER NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE progress_types (
    type_id INTEGER PRIMARY KEY AUTOINCREMENT,
    type_name TEXT NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE question_types (
    type_id INTEGER PRIMARY KEY AUTOINCREMENT,
    type_name TEXT NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE achievements (
    achievement_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    icon TEXT,
    condition_type TEXT NOT NULL,
    condition_value INTEGER NOT NULL
);

CREATE TABLE admins (
    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE,
    created_at TEXT DEFAULT (datetime('now')),
    is_active INTEGER DEFAULT 1,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE articles (
    article_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    author_id INTEGER NOT NULL,
    difficulty_level_id INTEGER NOT NULL,
    reading_time_minutes INTEGER,
    is_published INTEGER DEFAULT 1,
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    FOREIGN KEY (author_id) REFERENCES users(user_id),
    FOREIGN KEY (difficulty_level_id) REFERENCES difficulty_levels(level_id)
);

CREATE TABLE tests (
    test_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    category_id INTEGER NOT NULL,
    difficulty_level_id INTEGER NOT NULL,
    max_score INTEGER DEFAULT 100,
    time_limit_minutes INTEGER,
    is_active INTEGER DEFAULT 1,
    created_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    FOREIGN KEY (difficulty_level_id) REFERENCES difficulty_levels(level_id)
);

CREATE TABLE learning_progress (
    progress_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    article_id INTEGER,
    test_id INTEGER,
    progress_type_id INTEGER NOT NULL,
    score INTEGER,
    completed_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (article_id) REFERENCES articles(article_id),
    FOREIGN KEY (test_id) REFERENCES tests(test_id),
    FOREIGN KEY (progress_type_id) REFERENCES progress_types(type_id),
    CHECK (
        (article_id IS NOT NULL AND test_id IS NULL)
        OR (article_id IS NULL AND test_id IS NOT NULL)
    )
);

CREATE TABLE test_questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    test_id INTEGER NOT NULL,
    question_text TEXT NOT NULL,
    question_type_id INTEGER NOT NULL,
    points INTEGER NOT NULL DEFAULT 10,
    display_order INTEGER NOT NULL,
    FOREIGN KEY (test_id) REFERENCES tests(test_id),
    FOREIGN KEY (question_type_id) REFERENCES question_types(type_id)
);

CREATE TABLE question_options (
    option_id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER NOT NULL,
    option_text TEXT NOT NULL,
    is_correct INTEGER NOT NULL DEFAULT 0,
    display_order INTEGER NOT NULL,
    FOREIGN KEY (question_id) REFERENCES test_questions(question_id)
);

CREATE TABLE test_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    test_id INTEGER NOT NULL,
    score INTEGER NOT NULL,
    max_score INTEGER NOT NULL,
    time_spent_seconds INTEGER,
    completed_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (test_id) REFERENCES tests(test_id)
);

CREATE TABLE user_answers (
    answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    result_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    selected_option_id INTEGER NOT NULL,
    is_correct INTEGER NOT NULL,
    FOREIGN KEY (result_id) REFERENCES test_results(result_id),
    FOREIGN KEY (question_id) REFERENCES test_questions(question_id),
    FOREIGN KEY (selected_option_id) REFERENCES question_options(option_id)
);

CREATE TABLE user_achievements (
    user_achievement_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    achievement_id INTEGER NOT NULL,
    earned_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (achievement_id) REFERENCES achievements(achievement_id),
    UNIQUE (user_id, achievement_id)
);

CREATE TABLE user_avatars (
    avatar_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE,
    avatar_data BLOB,
    avatar_type TEXT,
    updated_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE coding_challenges (
    challenge_id INTEGER PRIMARY KEY AUTOINCREMENT,
    test_id INTEGER NOT NULL,
    step_number INTEGER NOT NULL,
    description TEXT NOT NULL,
    expected_code TEXT NOT NULL,
    points INTEGER DEFAULT 20,
    FOREIGN KEY (test_id) REFERENCES tests(test_id) ON DELETE CASCADE,
    UNIQUE (test_id, step_number)
);

CREATE INDEX IX_achievements_condition ON achievements(condition_type);
CREATE INDEX IX_articles_category ON articles(category_id);
CREATE INDEX IX_articles_difficulty ON articles(difficulty_level_id);
CREATE INDEX IX_progress_article ON learning_progress(article_id);
CREATE INDEX IX_progress_test ON learning_progress(test_id);
CREATE INDEX IX_progress_user ON learning_progress(user_id);
CREATE INDEX IX_options_question ON question_options(question_id);
CREATE INDEX IX_questions_test ON test_questions(test_id);
CREATE INDEX IX_results_test ON test_results(test_id);
CREATE INDEX IX_results_user ON test_results(user_id);
CREATE INDEX IX_tests_category ON tests(category_id);
CREATE INDEX IX_user_achievements_user ON user_achievements(user_id);
CREATE INDEX IX_answers_result ON user_answers(result_id);
