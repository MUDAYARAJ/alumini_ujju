CREATE_USERS = """
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120),
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
"""

CREATE_PROFILES = """
CREATE TABLE IF NOT EXISTS profiles (
    id SERIAL PRIMARY KEY,
    user_name INTEGER REFERENCES users(id) ON DELETE CASCADE,
    full_name VARCHAR(120) NOT NULL,
    bio TEXT,
    role VARCHAR(20) CHECK (role IN ('alumni','student')),
    created_at TIMESTAMP DEFAULT NOW()
);
"""

CREATE_TASKS = """
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    user_name INTEGER REFERENCES users(id) ON DELETE CASCADE,
    task_text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
"""
