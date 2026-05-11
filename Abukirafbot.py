import telebot
from telebot import types
import requests
import random
import threading
import time

TOKEN = "6597316789:AAGmpmovsRThhHZJOQXu4Evn87xREB0N0U8"
OWNER_ID = 5607476519
CHANNEL_ID = "@Abukiraf"
bot = telebot.TeleBot(TOKEN)

# حالات الأقسام
sniping_active_telegram1 = False
sniping_active_instagram = False
sniping_active_instagram2 = False
sniping_active_tiktok = False
sniping_active_telegram2 = False
sniping_active_safeum = False
sniping_active_snapchat = False

# قائمة الحظر والطلبات
banned_users = set()
pending_requests = {}

# --- التحقق من الاشتراك الإجباري ---
def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

# ╔══════════════════════════════╗
# ║        واجهة البداية 🌟       ║
# ╚══════════════════════════════╝
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id

    if user_id in banned_users:
        bot.send_message(message.chat.id, "🚫 أنت محظور من استخدام هذا البوت.")
        return

    if not is_subscribed(user_id):
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("✅ اشترك في القناة", url=f"https://t.me/{CHANNEL_ID[1:]}"))
        bot.send_message(message.chat.id, f"⚠️ يجب الاشتراك في قناة البوت أولاً:\n{CHANNEL_ID}", reply_markup=markup)
        return

    if user_id not in pending_requests:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("✅ قبول", callback_data=f"accept_{user_id}"))
        markup.add(types.InlineKeyboardButton("❌ رفض", callback_data=f"reject_{user_id}"))
        bot.send_message(OWNER_ID, f"🔔 طلب جديد من العضو:\n👤 {message.from_user.first_name}\n🆔 {user_id}", reply_markup=markup)
        pending_requests[user_id] = False
        bot.send_message(message.chat.id, "⏳ بانتظار موافقة المالك...")
        return

    if pending_requests[user_id]:
        show_main_menu(message.chat.id)
    else:
        bot.send_message(message.chat.id, "⏳ بانتظار موافقة المالك...")

# --- القائمة الرئيسية ---
def show_main_menu(chat_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("🎯 صيد تيليجرام 1", callback_data="start_telegram1"))
    markup.add(types.InlineKeyboardButton("💎 صيد إنستغرام", callback_data="start_instagram"))
    markup.add(types.InlineKeyboardButton("💎 صيد إنستغرام 2", callback_data="start_instagram2"))
    markup.add(types.InlineKeyboardButton("🚀 صيد تيك توك", callback_data="start_tiktok"))
    markup.add(types.InlineKeyboardButton("🎯 صيد تيليجرام 2", callback_data="start_telegram2"))
    markup.add(types.InlineKeyboardButton("🛡️ صيد سافيوم", callback_data="start_safeum"))
    markup.add(types.InlineKeyboardButton("👻 صيد سناب شات", callback_data="start_snapchat"))
    markup.add(types.InlineKeyboardButton("🛑 إيقاف جميع العمليات", callback_data="stop_all"))
    bot.send_message(chat_id, "🌟 مرحباً بك في أداة القناص أبوكايراف!\nاختر نوع العملية:", reply_markup=markup)

# ╔══════════════════════════════╗
# ║       دوال الصيد              ║
# ╚══════════════════════════════╝
def telegram_sniper(chat_id):
    global sniping_active_telegram1
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    bot.send_message(chat_id, "✅ بدأ صيد تيليجرام 1...")
    while sniping_active_telegram1:
        try:
            user = "".join(random.choices(chars, k=5))
            if user[0].isdigit():
                continue
            req = requests.get(f"https://t.me/{user}").text
            if 'tgme_action_button_new' in req or 'view in Telegram' not in req:
                bot.send_message(chat_id, f"🎯 يوزر تيليجرام متاح: @{user}")
            time.sleep(0.2)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)

def instagram_sniper(chat_id):
    global sniping_active_instagram
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    bot.send_message(chat_id, "✅ بدأ صيد إنستغرام...")
    while sniping_active_instagram:
        try:
            user = "".join(random.choices(chars, k=5))
            url = requests.post('https://www.instagram.com/accounts/web_create_ajax/attempt/',
                                headers={'user-agent':'Mozilla/5.0'},
                                data=f'email=test%40gmail.com&username={user}&first_name=&opt_into_one_tap=false')
            if '"username_is_taken"' not in url.text:
                bot.send_message(chat_id, f"💎 يوزر إنستغرام متاح: {user}")
            time.sleep(0.5)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)

# --- إنستغرام 2 ---
insta_chars = "sgwiwphwfczzbnxmskagwppqdyu91636389262791"
ajw_chars = "._"

def instaa2(user, chat_id):
    try:
        url = requests.post(
            'https://www.instagram.com/accounts/web_create_ajax/attempt/',
            headers={'user-agent':'Mozilla/5.0','x-ig-app-id':'936619743392459','content-type':'application/x-www-form-urlencoded'},
            data=f'email=test%40gmail.com&username={user}&first_name=&opt_into_one_tap=false'
        )
        if '"username_is_taken"' in url.text or '"errors": {"username":' in url.text:
            bot.send_message(chat_id, f"❌ مستخدم محجوز: {user}")
        else:
            bot.send_message(chat_id, f"✅ يوزر متاح: {user}")
            god = f"usernem : [ {user} ]"
            bot.send_message(OWNER_ID, god)
    except Exception as e:
        bot.send_message(chat_id, f"⚠️ خطأ أثناء الفحص: {e}")

def instagram2_sniper(chat_id):
    global sniping_active_instagram2
    bot.send_message(chat_id, "✅ بدأ صيد إنستغرام 2...")
    while sniping_active_instagram2:
        try:
            v1 = random.choice(insta_chars)
            v2 = random.choice(insta_chars)
            v3 = random.choice(insta_chars)
            v4 = random.choice(insta_chars)
            v5 = random.choice(ajw_chars)
            user1 = v5+v1+v2+v3+v4
            user2 = v1+v5+v2+v3+v4
            user3 = v1+v2+v5+v3+v4
            user4 = v1+v2+v3+v5+v4
            user = random.choice([user1, user2, user3, user4])
            instaa2(user, chat_id)
            time.sleep(0.5)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)

# --- تيك توك ---
def check_username(user, chat_id):
    headers = {"user-agent": "Mozilla/5.0"}
    try:
        g = requests.get(f'https://www.tiktok.com/@{user}', headers=headers).text
        if '"id":"' in g:
            bot.send_message(chat_id, f"❌ مستخدم محجوز: {user}")
        else:
            bot.send_message(chat_id, f"✅ يوزر تيك توك متاح: @{user}\nBy : @Abukiraf")
            bot.send_message(OWNER_ID, f"🎯 يوزر تيك توك متاح: @{user}")
    except Exception as e:
        bot.send_message(chat_id, f"⚠️ خطأ أثناء الفحص: {e}")

def tiktok_sniper(chat_id):
    global sniping_active_tiktok
    bot.send_message(chat_id, "✅ بدأ صيد تيك توك...")
    while sniping_active_tiktok:
        try:
            user = "".join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789') for i in range(4))
            if user[0] != '.' and user[-1] != '.':
                check_username(user, chat_id)
            time.sleep(0.5)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)
#صيدتلجرام2
def telegram2_sniper(chat_id):
    global sniping_active_telegram2
    bot.send_message(chat_id, "✅ بدأ صيد تيليجرام 2...")
    while sniping_active_telegram2:
        try:
            A1 = "abcdefghijklmnopqrstuvwxyz"
            A2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            A3 = "0123456789"
            A4 = "_"
            user = random.choice(A1)+random.choice(A2)+random.choice(A3)+random.choice(A4)+random.choice(A2)
            re = requests.get(f'https://t.me/{user}')
            if "tgme_username_link" in re.text:
                bot.send_message(chat_id, f"🎯 يوزر تيليجرام 2 متاح: @{user}")
            time.sleep(1)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)
#صيد سافيوم
def safeum_sniper(chat_id):
    global sniping_active_safeum
    bot.send_message(chat_id, "✅ بدأ صيد سافيوم...")
    while sniping_active_safeum:
        try:
            user = "".join(random.choice("abcdefghijklmnopqrstuvwxyz") for i in range(10))
            tlg = f"""🛡️ صيد سافيوم جديد ☑
❯❯❯ اسم الحساب: {user}
❯❯❯ كلمة السر: hhhh
❯❯❯ انضم لقناتنا: @Abukiraf"""
            bot.send_message(chat_id, tlg)
            time.sleep(1)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)
#صيد سنابشات
def snapchat_sniper(chat_id):
    global sniping_active_snapchat
    bot.send_message(chat_id, "✅ بدأ صيد سناب شات...")
    while sniping_active_snapchat:
        try:
            user = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=5))
            api = f"https://www.snapchat.com/add/{user}"
            url = requests.get(api, headers={"user-agent":"Mozilla/5.0"})
            if url.status_code == 404:
                bot.send_message(chat_id, f"👻 يوزر سناب شات متاح: {user}")
            time.sleep(0.5)
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ خطأ: {e}")
            time.sleep(1)            
# ╔══════════════════════════════╗
# ║       منطق الأزرار           ║
# ╚══════════════════════════════╝
@bot.callback_query_handler(func=lambda call: True)
def callback_logic(call):
    global sniping_active_telegram1, sniping_active_instagram, sniping_active_instagram2
    global sniping_active_tiktok, sniping_active_telegram2, sniping_active_safeum, sniping_active_snapchat

    if call.data.startswith("accept_"):
        user_id = int(call.data.split("_")[1])
        pending_requests[user_id] = True
        bot.send_message(user_id, "✅ تمت الموافقة من المالك، يمكنك استخدام البوت الآن.")
        show_main_menu(user_id)
        bot.send_message(OWNER_ID, f"👍 تمت الموافقة على العضو ID: {user_id}")

    elif call.data.startswith("reject_"):
        user_id = int(call.data.split("_")[1])
        pending_requests[user_id] = False
        bot.send_message(user_id, "❌ تم رفض طلبك من المالك.")
        bot.send_message(OWNER_ID, f"👎 تم رفض العضو ID: {user_id}")

    elif call.data == "start_telegram1":
        sniping_active_telegram1 = True
        threading.Thread(target=telegram_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_instagram":
        sniping_active_instagram = True
        threading.Thread(target=instagram_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_instagram2":
        sniping_active_instagram2 = True
        threading.Thread(target=instagram2_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_tiktok":
        sniping_active_tiktok = True
        threading.Thread(target=tiktok_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_telegram2":
        sniping_active_telegram2 = True
        threading.Thread(target=telegram2_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_safeum":
        sniping_active_safeum = True
        threading.Thread(target=safeum_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "start_snapchat":
        sniping_active_snapchat = True
        threading.Thread(target=snapchat_sniper, args=(call.message.chat.id,), daemon=True).start()

    elif call.data == "stop_all":
        sniping_active_telegram1 = False
        sniping_active_instagram = False
        sniping_active_instagram2 = False
        sniping_active_tiktok = False
        sniping_active_telegram2 = False
        sniping_active_safeum = False
        sniping_active_snapchat = False
        bot.send_message(call.message.chat.id, "❌ تم إيقاف جميع العمليات.")

# ╔══════════════════════════════╗
# ║       تشغيل البوت            ║
# ╚══════════════════════════════╝
if __name__ == "__main__":
    print("✅ بوت أبوكايراف يعمل الآن (تيليجرام1 + إنستغرام + إنستغرام2 + تيك توك + تيليجرام2 + سافيوم + سناب شات) | المطور @Abukiraf")
    bot.infinity_polling()
