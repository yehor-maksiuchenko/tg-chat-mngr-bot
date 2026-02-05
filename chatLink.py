import secrets
import sqlite3

def init_db():
    conn = sqlite3.connect("data/data.db")
    conn.execute("PRAGMA foreign_keys = ON;")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS link_groups (
        GroupID INTEGER PRIMARY KEY,
        UserID INTEGER NOT NULL
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS group_chats (
        GroupToChatID INTEGER PRIMARY KEY,
        GroupID INTEGER NOT NULL,
        ChatID INTEGER NOT NULL,
        FOREIGN KEY (GroupID)
            REFERENCES link_groups (GroupID)
            ON DELETE CASCADE
    );
    """)

    conn.commit()
    conn.close()

def link_chat_request(usr_id: int, chat_id: int, second_chat_id: int):
    conn = sqlite3.connect("data/data.db")
    cursor = conn.cursor()


    
    conn.commit()
    conn.close()
