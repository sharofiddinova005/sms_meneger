import psycopg2

# === BAZAGA ULANISH ===
def connect_db():
    return psycopg2.connect(
        dbname="contact_sms_db",   # 🔹 PostgreSQL dagi bazang nomi
        user="postgres",           # 🔹 foydalanuvchi
        password="1234",           # 🔹 parolingni yoz
        host="localhost",
        port="5432"
    )

# === JADVALLAR YARATISH ===
def create_tables():
    conn = connect_db()
    cur = conn.cursor()

    # Contact jadvali
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            phone VARCHAR(20) UNIQUE
        )
    """)

    # SMS jadvali
    cur.execute("""
        CREATE TABLE IF NOT EXISTS sms (
            id SERIAL PRIMARY KEY,
            contact_id INTEGER REFERENCES contacts(id) ON DELETE CASCADE,
            message TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
    print(" Jadval(lar) yaratildi!")


# === CONTACT FUNKSIYALARI ===
def add_contact(name, phone):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    cur.close()
    conn.close()
    print(" Kontakt qo‘shildi!")


def view_contacts():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contacts")
    rows = cur.fetchall()
    print("\n--- Kontaktlar ro‘yxati ---")
    for r in rows:
        print(f"{r[0]}. {r[1]} — {r[2]}")
    cur.close()
    conn.close()


def delete_contact(contact_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
    conn.commit()
    cur.close()
    conn.close()
    print(" Kontakt o‘chirildi!")


# === SMS FUNKSIYALARI ===
def add_sms(contact_id, message):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO sms (contact_id, message) VALUES (%s, %s)", (contact_id, message))
    conn.commit()
    cur.close()
    conn.close()
    print("SMS qo‘shildi!")


def view_sms():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT sms.id, contacts.name, sms.message
        FROM sms
        JOIN contacts ON sms.contact_id = contacts.id
    """)
    rows = cur.fetchall()
    print("\n--- SMS ro‘yxati ---")
    for r in rows:
        print(f"{r[0]}. {r[1]}: {r[2]}")
    cur.close()
    conn.close()


def delete_sms(sms_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM sms WHERE id = %s", (sms_id,))
    conn.commit()
    cur.close()
    conn.close()
    print("SMS o‘chirildi!")


# ===  ASOSIY MENU ===
def main():
    while True:
        print("""
=====  CONTACT & SMS MANAGER =====
1. Jadval yaratish
2. Kontakt qo‘shish
3. Barcha kontaktlarni ko‘rish
4. Kontaktni o‘chirish
5. SMS qo‘shish
6. Barcha SMSlarni ko‘rish
7. SMSni o‘chirish
8. Chiqish
""")
        tanlov = input("Tanlang (1-8): ")

        if tanlov == "1":
            create_tables()
        elif tanlov == "2":
            name = input("Ism: ")
            phone = input("Telefon: ")
            add_contact(name, phone)
        elif tanlov == "3":
            view_contacts()
        elif tanlov == "4":
            contact_id = int(input("O‘chiriladigan kontakt ID: "))
            delete_contact(contact_id)
        elif tanlov == "5":
            contact_id = int(input("Kontakt ID: "))
            message = input("Xabar matni: ")
            add_sms(contact_id, message)
        elif tanlov == "6":
            view_sms()
        elif tanlov == "7":
            sms_id = int(input("O‘chiriladigan SMS ID: "))
            delete_sms(sms_id)
        elif tanlov == "8":
            print("Dasturdan chiqildi ")
            break
        else:
            print("❌ Noto‘g‘ri tanlov, qayta urinib ko‘ring.")


if __name__ == "__main__":
    main()

