CREATE TABLE IF NOT EXISTS todos (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO todos (title, description, completed) VALUES 
    ('Learn Docker', 'Complete the Docker assignment', false),
    ('Build Multi-container App', 'Create 3+ services with persistent volume', false),
    ('Write Documentation', 'Create comprehensive README', false);
