import telebot
from telebot import types
import random
import string
import time

# New Token Integrated
TOKEN = "8797273435:AAEE2XZnk7M24VSnh7_p4Z14sGMexxWf4f4"
bot = telebot.TeleBot(TOKEN)

# Helper function for Tracking IDs
def generate_tracking_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

# --- MAIN INTERFACE ---
@bot.message_handler(commands=['start'])
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🌐 Website Development")
    btn2 = types.KeyboardButton("🤖 Telegram Bot Services")
    btn3 = types.KeyboardButton("🔍 Consult with Stalker")
    btn4 = types.KeyboardButton("🛠 Technical Support")
    btn5 = types.KeyboardButton("💻 Our Official Website")
    markup.add(btn1, btn2, btn3, btn4, btn5)
    
    welcome_msg = "Welcome to S04 Digital Solutions. Professional programming and OSINT services."
    bot.send_message(message.chat.id, welcome_msg, reply_markup=markup, parse_mode="Markdown")

# --- 1. WEBSITE DEVELOPMENT ---
@bot.message_handler(func=lambda m: m.text == "🌐 Website Development")
def web_dev(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Customer Service Portal", callback_data="web_order"))
    markup.add(types.InlineKeyboardButton("Product Showcase / E-commerce", callback_data="web_order"))
    markup.add(types.InlineKeyboardButton("Personal Portfolio", callback_data="web_order"))
    bot.send_message(message.chat.id, "Select your preferred web platform category:", reply_markup=markup)

# --- 2. TELEGRAM BOT SERVICES ---
@bot.message_handler(func=lambda m: m.text == "🤖 Telegram Bot Services")
def bot_dev(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Admin Panel Bot", callback_data="bot_order"))
    markup.add(types.InlineKeyboardButton("Personal Use Bot", callback_data="bot_order"))
    markup.add(types.InlineKeyboardButton("Custom Tailored Solution", callback_data="bot_order"))
    bot.send_message(message.chat.id, "Select the architectural type of your bot:", reply_markup=markup)

# --- 3. STALKER CONSULTATION ---
@bot.message_handler(func=lambda m: m.text == "🔍 Consult with Stalker")
def stalker_menu(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Official OSINT Data", callback_data="stalk_off"))
    markup.add(types.InlineKeyboardButton("Private Intelligence 😈", callback_data="stalk_priv"))
    bot.send_message(message.chat.id, "Advanced data gathering options:", reply_markup=markup)

# --- CALLBACKS & LOGIC ---
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    if call.data in ["web_order", "bot_order"]:
        prompt = ("Please enter your project specifications and reference data.\n\n"
                  "Note: Our administrators will evaluate the cost and delivery timeline. You will be notified shortly via this terminal.")
        sent = bot.send_message(call.message.chat.id, prompt, parse_mode="Markdown")
        bot.register_next_step_handler(sent, finalize_registration)
    
    elif call.data == "stalk_off":
        prompt = ("Enter the Company Name or Corporate Email Address. Provide full context for the search.\n\n"
                  "Note: We also provide data on restaurants, discounts, and regional logistics 😈.")
        sent = bot.send_message(call.message.chat.id, prompt)
        bot.register_next_step_handler(sent, finalize_registration)
        
    elif call.data == "stalk_priv":
        bot.send_message(call.message.chat.id, "Apologies, this sector has not yet received legal authorization, brother 🗿.")

def finalize_registration(message):
    t_id = generate_tracking_id()
    bot.reply_to(message, f"✅ Order Registered!\n\nYour Unique Tracking ID: {t_id}\nPlease stay tuned for an update from our team.", parse_mode="Markdown")# --- 4. SUPPORT & 5. WEBSITE ---
@bot.message_handler(func=lambda m: m.text == "🛠 Technical Support")
def support(message):
    bot.send_message(message.chat.id, "Contact Admin for direct inquiries: @s04_1")

@bot.message_handler(func=lambda m: m.text == "💻 Our Official Website")
def our_site(message):
    bot.send_message(message.chat.id, "Official Link & Portfolio ✔️\nhttps://vermillion-biscotti-ac5c0amusti-agenc.netlify.app/")

# --- PERMANENT RUN LOGIC (Always Online) ---
print("S04 Robot is now Online and Monitoring...")

while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=20)
    except Exception as e:
        print(f"Connection lost: {e}. Reconnecting in 5 seconds...")
        time.sleep(5)
