# WhatsApp Bulk Messenger (via pywhatkit)

This project automates sending WhatsApp messages to multiple phone numbers using **pywhatkit**.  
It is useful for community outreach, event reminders, and automated broadcasts.

---

## ✨ Features
- Send WhatsApp messages to multiple numbers automatically.
- Keeps track of already sent numbers in `sent_numbers.txt`.
- Logs failed deliveries in `failed_numbers.txt`.
- Adds a safe **time gap** between each message to avoid blocking.
- Supports graceful exit with `Ctrl+C`.

---

## ⚙️ Requirements
- Python 3.7+
- Google Chrome installed
- Active WhatsApp Web session (you must log in once in your browser)

---

## 📥 Installation
1. Clone the repo:
   ```bash
   git clone https://github.com/0xdavv/whatsapp-bulk-sender.git
   cd whatsapp-bulk-sender


2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

1. Edit the script to add:

   * Your **phone numbers** in the `numbers` list.
   * Your **message** in the `message` variable.

2. Run the script:

   ```bash
   python main.py
   ```

3. Watch your browser open WhatsApp Web and send the messages at the scheduled times.

---

## 📂 Files

* `main.py` → Main script.
* `sent_numbers.txt` → Stores numbers that already received the message.
* `failed_numbers.txt` → Stores numbers that failed to receive messages.

---

## ⚠️ Notes

* Messages are **scheduled a few minutes ahead** by default.
* Make sure Chrome is installed and set as your default browser.
* If a number is not on WhatsApp, it will be logged in `failed_numbers.txt`.

---

## 📜 License

MIT License. Free to use and modify.

````