"""
Д.З. Створити таблицю БД з додатковими даними користувача:
user_data: user_data_id, user_id, user_data_phone, user_data_work_email,
user_data_telegram ... Додати метод до DAO, додати скріншоти.
"""
import json
import uuid

import mysql.connector


class UserDao:
    def __init__(self, ini_file: str = "db.json"):
        with open(ini_file, encoding="utf-8") as file:
            self.db = mysql.connector.connect(**json.load(file))

    def close(self) -> None:
        self.db.close()

    # ---------------------------------------------------------------- DDL
    def install(self) -> None:
        self._execute("""CREATE TABLE IF NOT EXISTS users(
            user_id         CHAR(36)     PRIMARY KEY,
            user_name       VARCHAR(128) NOT NULL,
            user_email      VARCHAR(256) NOT NULL UNIQUE,
            user_created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
            user_deleted_at DATETIME     NULL
        ) ENGINE = InnoDB, DEFAULT CHARSET = utf8mb4, COLLATE utf8mb4_unicode_ci""")
        # додаткові дані 1:1 з користувачем (UNIQUE user_id), каскадне видалення
        self._execute("""CREATE TABLE IF NOT EXISTS user_data(
            user_data_id         CHAR(36)     PRIMARY KEY,
            user_id              CHAR(36)     NOT NULL UNIQUE,
            user_data_phone      VARCHAR(32)  NULL,
            user_data_work_email VARCHAR(256) NULL,
            user_data_telegram   VARCHAR(64)  NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        ) ENGINE = InnoDB, DEFAULT CHARSET = utf8mb4, COLLATE utf8mb4_unicode_ci""")

    # ---------------------------------------------------------------- users
    def add_user(self, name: str, email: str) -> str:
        user_id = str(uuid.uuid4())
        self._execute("INSERT INTO users(user_id, user_name, user_email) VALUES (%s, %s, %s)",
                      (user_id, name, email))
        return user_id

    def find_user_id(self, email: str) -> str | None:
        rows = self._query("SELECT user_id FROM users WHERE user_email = %s", (email,))
        return rows[0]["user_id"] if rows else None

    # ---------------------------------------------------------------- user_data (нове ДЗ)
    def set_user_data(self, user_id: str, phone: str | None = None,
                      work_email: str | None = None, telegram: str | None = None) -> None:
        """Створює або оновлює додаткові дані користувача (upsert за user_id)"""
        self._execute("""INSERT INTO user_data(user_data_id, user_id, user_data_phone,
                                               user_data_work_email, user_data_telegram)
                         VALUES (%s, %s, %s, %s, %s)
                         ON DUPLICATE KEY UPDATE
                            user_data_phone      = VALUES(user_data_phone),
                            user_data_work_email = VALUES(user_data_work_email),
                            user_data_telegram   = VALUES(user_data_telegram)""",
                      (str(uuid.uuid4()), user_id, phone, work_email, telegram))

    def get_user_data(self, user_id: str) -> dict | None:
        rows = self._query("SELECT * FROM user_data WHERE user_id = %s", (user_id,))
        return rows[0] if rows else None

    def get_users_with_data(self) -> list[dict]:
        """Користувачі разом з додатковими даними (LEFT JOIN: дані можуть бути відсутні)"""
        return self._query("""SELECT u.user_name, u.user_email,
                                     d.user_data_phone, d.user_data_work_email, d.user_data_telegram
                              FROM users u LEFT JOIN user_data d ON d.user_id = u.user_id
                              WHERE u.user_deleted_at IS NULL ORDER BY u.user_name""")

    # ---------------------------------------------------------------- helpers
    def _execute(self, sql: str, params: tuple = ()) -> None:
        cursor = self.db.cursor()
        try:
            cursor.execute(sql, params)
            self.db.commit()
        finally:
            cursor.close()

    def _query(self, sql: str, params: tuple = ()) -> list[dict]:
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute(sql, params)
            return cursor.fetchall()
        finally:
            cursor.close()


def main() -> None:
    dao = UserDao()
    dao.install()
    print("Таблиці users і user_data готові")
    for name, email, phone, work, tg in (
        ("Ілля", "illia@example.com", "+380501234567", "illia@work.example.com", "@illia"),
        ("Олена", "olena@example.com", "+380671112233", None, "@olena"),
        ("Без даних", "nodata@example.com", None, None, None),
    ):
        uid = dao.find_user_id(email) or dao.add_user(name, email)
        if phone or work or tg:
            dao.set_user_data(uid, phone, work, tg)
    print(f"\n{'name':<10} {'email':<20} {'phone':<15} {'work email':<24} telegram")
    for r in dao.get_users_with_data():
        print(f"{r['user_name']:<10} {r['user_email']:<20} {str(r['user_data_phone']):<15} "
              f"{str(r['user_data_work_email']):<24} {r['user_data_telegram']}")
    dao.close()


if __name__ == "__main__":
    main()
