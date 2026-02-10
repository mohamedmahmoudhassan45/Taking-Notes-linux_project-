-- Create the database
CREATE DATABASE notes_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Use the database
USE notes_db;

-- Create the notes table
CREATE TABLE notes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  content TEXT CHARACTER SET utf8mb4,  -- supports Arabic content
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
