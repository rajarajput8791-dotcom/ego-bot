import telebot
import time
import random
import json
import os
import threading
from flask import Flask
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN =  "9039888931:AAH3EGK_zpqiV6JmbVBKzo8Avjpi94p5Cgo"
ADMIN_ID = 8982920839
SUPPORT_USERNAME = "@EgoDigitalMarket"
BASE_URL = "https://ego-bot-a3ai.onrender.com"
DATA_FILE = "ego_bot_data.json"

bot = telebot.TeleBot(BOT_TOKEN)
user_state = {}
app = Flask(__name__)

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {"qr_file_id": None, "orders": {}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

bot_data = load_data()

@app.route('/')
def home():
    return "Ego Digital Market Bot is Live 24/7!"

@app.route('/delivery/<oid>/<token>')
def view_delivery(oid, token):
    data = load_data()
    order = data["orders"].get(oid)
    if not order or order.get("secret") != token or not order.get("code"):
        return "<h2 style='font-family:sans-serif;text-align:center;margin-top:50px;'>Order not found or not verified yet.</h2>", 404

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Order #{oid} - Ego Digital Market</title>
        <style>
            body {{
                background-color: #ffffff;
                color: #111111;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                margin: 0;
                padding: 25px;
            }}
            .box {{
                max-width: 480px;
                margin: 20px auto;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                padding: 22px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            }}
            h2 {{ margin-top: 0; color: #000000; font-size: 20px; }}
            .row {{ margin: 12px 0; font-size: 15px; color: #333333; }}
            .code-box {{
                background: #f5f7fa;
                border: 1px dashed #333333;
                padding: 15px;
                font-size: 18px;
                font-weight: bold;
                letter-spacing: 1px;
                text-align: center;
                border-radius: 6px;
                margin: 18px 0;
                word-break: break-all;
            }}
            button {{
                width: 100%;
                padding: 12px;
                background: #111111;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                font-size: 15px;
                font-weight: bold;
                cursor: pointer;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <h2>✅ Ego Digital Market</h2>
            <div class="row"><b>Order ID:</b> #{oid}</div>
            <div class="row"><b>Product:</b> {order['product']}</div>
            <div class="row"><b>Amount Paid:</b> ₹{order['price']}.00</div>
            <div class="row"><b>Your Digital Code:</b></div>
            <div class="code-box" id="codeText">{order['code']}</div>
            <button onclick="copyCode()">Copy Code</button>
        </div>
        <script>
            function copyCode() {{
                var text = document.getElementById("codeText").innerText;
                navigator.clipboard.writeText(text);
                alert("Code Copied!");
            }}
        </script>
    </body>
    </html>
    """

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

REDEEM_LIST_6 = [
    ("$100-$150 | ₹888", "888"),
    ("$200-$300 | ₹999", "999"),
    ("$300-$400 | ₹1,111", "1111"),
    ("$400-$500 | ₹1,399", "1399"),
    ("$500-$600 | ₹1,599", "1599"),
    ("$600-$1000 | ₹1,999", "1999")
]

CATEGORY_8_PRODUCTS = {
    "play_redeem": ("▶️ Play Redeem Code", REDEEM_LIST_6),
    "amazon_redeem": ("📦 Amazon Code", REDEEM_LIST_6),
    "flipkart_redeem": ("🛍️ Flipkart Code", REDEEM_LIST_6),
    "freefire_redeem": ("🔥 Free Fire Code", REDEEM_LIST_6),
    "bgmi_redeem": ("🎮 BGMI Code", REDEEM_LIST_6),
    "weplay_redeem": ("🎲 WePlay Code", REDEEM_LIST_6),
    "steam_redeem": ("🕹️ Steam Gift Code", REDEEM_LIST_6),
    "combo_redeem": ("🎁 All-in-One Redeem Pack", REDEEM_LIST_6)
}

VOUCHER_LIST_4 = [
    ("$100-$150 | ₹888", "888"),
    ("$300-$400 | ₹1,111", "1111"),
    ("$500-$600 | ₹1,599", "1599"),
    ("$600-$1000 | ₹1,999", "1999")
]

CATEGORY_5_PRODUCTS = {
    "v_freefire": ("🔥 Free Fire", VOUCHER_LIST_4),
    "v_amazon": ("📦 Amazon", VOUCHER_LIST_4),
    "v_flipkart": ("🛍️ Flipkart", VOUCHER_LIST_4),
    "v_bgmi": ("🎮 BGMI", VOUCHER_LIST_4),
    "v_weplay": ("🎲 WePlay", VOUCHER_LIST_4)
}

def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        KeyboardButton("🛒 Buy Redeem Codes"),
        KeyboardButton("🎁 Buy Gift Vouchers"),
        KeyboardButton("📦 My Orders"),
        KeyboardButton("ℹ️ How to Buy"),
        KeyboardButton("💬 Support")
    )
    return markup

def payment_action_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add(
        KeyboardButton("📸 Upload Payment Screenshot"),
        KeyboardButton("❌ Cancel")
    )
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_state.pop(message.from_user.id, None)
    bot.send_message(
        message.chat.id,
        "👋 <b>Welcome to Ego Digital Market</b>\n\nChoose an option below:",
        parse_mode="HTML",
        reply_markup=main_menu()
    )

@bot.message_handler(commands=['myid'])
def get_my_id(message):
    bot.reply_to(
        message,
        f"🆔 Aapki Telegram ID: <code>{message.from_user.id}</code>\n"
        f"Code mein ADMIN_ID: <code>{ADMIN_ID}</code>",
        parse_mode="HTML"
    )

@bot.message_handler(commands=['setqr'])
def set_qr_command(message):
    if message.from_user.id != ADMIN_ID:
        return
    user_state[message.from_user.id] = {"step": "setting_qr"}
    bot.send_message(
        message.chat.id,
        "📷 Apne <b>Payment QR Code ki photo</b> abhi is chat mein bhejein!",
        parse_mode="HTML"
    )

@bot.message_handler(func=lambda m: m.text == "❌ Cancel")
def cancel_order(message):
    user_state.pop(message.from_user.id, None)
    bot.send_message(
        message.chat.id,
        "👋 <b>Welcome to Ego Digital Market</b>\n\nChoose an option below:",
        parse_mode="HTML",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "🛒 Buy Redeem Codes")
def show_8_categories(message):
    markup = InlineKeyboardMarkup(row_width=1)
    for key, (title, _) in CATEGORY_8_PRODUCTS.items():
        markup.add(InlineKeyboardButton(title, callback_data=f"cat8|{key}"))
    markup.add(InlineKeyboardButton("🏠 Home", callback_data="go_home"))
    bot.send_message(
        message.chat.id,
        "🛒 <b>Buy Redeem Codes</b>\n\nSelect a product:",
        parse_mode="HTML",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "🎁 Buy Gift Vouchers")
def show_5_categories(message):
    markup = InlineKeyboardMarkup(row_width=1)
    for key, (title, _) in CATEGORY_5_PRODUCTS.items():
        markup.add(InlineKeyboardButton(title, callback_data=f"cat5|{key}"))
    markup.add(InlineKeyboardButton("🏠 Home", callback_data="go_home"))
    bot.send_message(
        message.chat.id,
        "🎁 <b>Buy Gift Vouchers</b>\n\nSelect the product you want to purchase.\nChoose a product below to see its price and payment option.",
        parse_mode="HTML",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("cat8|"))
def show_6_prices(call):
    bot.answer_callback_query(call.id)
    cat_key = call.data.split("|")[1]
    title, packs = CATEGORY_8_PRODUCTS[cat_key]
    markup = InlineKeyboardMarkup(row_width=1)
    for idx, (pack_label, _) in enumerate(packs):
        markup.add(InlineKeyboardButton(f"💵 {pack_label}", callback_data=f"buy8|{cat_key}|{idx}"))
    markup.add(InlineKeyboardButton("⬅️ Categories", callback_data="back_8"))
    markup.add(InlineKeyboardButton("🏠 Home", callback_data="go_home"))

    text = (
        f"💳 <b>{title}</b>\n\n"
        f"Select Value / Price:\n\n"
        f"💵 Value = product value\n"
        f"💰 Price = amount to pay"
    )
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("cat5|"))
def show_4_prices(call):
    bot.answer_callback_query(call.id)
    cat_key = call.data.split("|")[1]
    title, packs = CATEGORY_5_PRODUCTS[cat_key]
    markup = InlineKeyboardMarkup(row_width=1)
    for idx, (pack_label, _) in enumerate(packs):
        markup.add(InlineKeyboardButton(f"💵 {pack_label}", callback_data=f"buy5|{cat_key}|{idx}"))
    markup.add(InlineKeyboardButton("⬅️ Products", callback_data="back_5"))
    markup.add(InlineKeyboardButton("🏠 Home", callback_data="go_home"))

    text = (
        f"💳 <b>{title}</b>\n\n"
        f"Select Value / Price:\n\n"
        f"💵 Value = product value\n"
        f"💰 Price = amount to pay"
    )
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "back_8")
def back_to_8_cats(call):
    bot.answer_callback_query(call.id)
    bot.delete_message(call.message.chat.id, call.message.message_id)
    show_8_categories(call.message)

@bot.callback_query_handler(func=lambda call: call.data == "back_5")
def back_to_5_cats(call):
    bot.answer_callback_query(call.id)
    bot.delete_message(call.message.chat.id, call.message.message_id)
    show_5_categories(call.message)

@bot.callback_query_handler(func=lambda call: call.data == "go_home")
def go_home(call):
    bot.answer_callback_query(call.id)
    bot.delete_message(call.message.chat.id, call.message.message_id)
    send_welcome(call.message)

@bot.callback_query_handler(func=lambda call: call.data.startswith(("buy8|", "buy5|")))
def send_payment_qr(call):
    bot.answer_callback_query(call.id)
    prefix, cat_key, idx_str = call.data.split("|")
    source_dict = CATEGORY_8_PRODUCTS if prefix == "buy8" else CATEGORY_5_PRODUCTS
    title, packs = source_dict[cat_key]
    pack_label, price = packs[int(idx_str)]
    value_part = pack_label.split("|")[0].strip()
    ref_id = f"EDM{int(time.time())}{random.randint(10, 99)}"

    user_state[call.from_user.id] = {
        "step": "wait_btn",
        "product": f"{title} ({pack_label})",
        "price": price,
        "ref_id": ref_id
    }

    details_msg = (
        f"💳 <b>PAYMENT DETAILS</b>\n\n"
        f"📦 <b>Product:</b> {title}\n"
        f"💵 <b>Value:</b> {value_part}\n"
        f"💰 <b>Amount:</b> ₹{price}.00\n"
        f"🆔 <b>Reference:</b> <code>{ref_id}</code>\n\n"
        f"📋 <b>PAYMENT INSTRUCTIONS</b>\n"
        f"1️⃣ Scan the QR code below using PhonePe.\n"
        f"2️⃣ Check that the amount is exactly ₹{price}.00.\n"
        f"3️⃣ Complete your payment.\n"
        f"4️⃣ Upload your payment screenshot.\n"
        f"5️⃣ Enter your Transaction ID / UTR.\n\n"
        f"⚠️ <b>Make sure your screenshot shows the Transaction ID / UTR.</b>"
    )
    bot.send_message(call.message.chat.id, details_msg, parse_mode="HTML")

    qr_caption = (
        f"💳 <b>Ego Digital Market Payment QR</b>\n\n"
        f"📦 {title}\n"
        f"💰 <b>Amount:</b> ₹{price}.00\n"
        f"🆔 <b>Ref:</b> <code>{ref_id}</code>\n\n"
        f"📱 Scan using PhonePe / UPI.\n"
        f"👇 After payment, tap <b>Upload Payment Screenshot</b> to continue."
    )

    if bot_data.get("qr_file_id"):
        bot.send_photo(
            call.message.chat.id,
            bot_data["qr_file_id"],
            caption=qr_caption,
            parse_mode="HTML",
            reply_markup=payment_action_menu()
        )
    else:
        bot.send_message(
            call.message.chat.id,
            "⚠️ QR Code abhi set nahi hai. Admin pehle bot mein <code>/setqr</code> bhej kar apni QR photo upload karein.",
            parse_mode="HTML",
            reply_markup=payment_action_menu()
        )

@bot.message_handler(func=lambda m: m.text == "📸 Upload Payment Screenshot")
def ask_screenshot(message):
    state = user_state.get(message.from_user.id)
    if not state or "product" not in state:
        bot.send_message(message.chat.id, "Please select a product first.", reply_markup=main_menu())
        return
    state["step"] = "wait_photo"
    bot.send_message(message.chat.id, "📸 Please send your <b>Payment Screenshot</b> now:", parse_mode="HTML")

@bot.message_handler(content_types=['photo'])
def receive_photo(message):
    user_id = message.from_user.id
    state = user_state.get(user_id)

    if state and state.get("step") == "setting_qr" and user_id == ADMIN_ID:
        bot_data["qr_file_id"] = message.photo[-1].file_id
        save_data(bot_data)
        user_state.pop(user_id, None)
        bot.send_message(
            message.chat.id,
            "✅ <b>Aapka Payment QR Code save ho gaya hai!</b>",
            parse_mode="HTML",
            reply_markup=main_menu()
        )
        return

    if not state or state.get("step") != "wait_photo":
        return

    state["photo_id"] = message.photo[-1].file_id
    if message.caption:
        finalize_order(message, message.caption.strip())
    else:
        state["step"] = "wait_utr"
        bot.send_message(message.chat.id, "🔢 Now type and send your <b>12-digit Transaction ID / UTR</b>:", parse_mode="HTML")

@bot.message_handler(func=lambda m: user_state.get(m.from_user.id, {}).get("step") == "wait_utr")
def receive_utr(message):
    finalize_order(message, message.text.strip())

def send_admin_alert(order_id, user_id, username, product, price, utr, photo_id):
    admin_cap = (
        f"🚨 <b>New Order Alert #{order_id}</b>\n"
        f"👤 User: @{username} (<code>{user_id}</code>)\n"
        f"📦 Product: {product}\n"
        f"💰 Amount: ₹{price}\n"
        f"🔢 UTR: <code>{utr}</code>\n\n"
        f"✅ Approve &amp; Send Code:\n<code>/deliver {order_id} YOUR_REDEEM_CODE</code>\n\n"
        f"❌ Reject / Cancel Order:\n<code>/reject {order_id}</code>"
    )
    try:
        bot.send_photo(ADMIN_ID, photo_id, caption=admin_cap, parse_mode="HTML")
    except Exception as e:
        print(f"Photo alert failed for Order #{order_id}: {e}")
        try:
            bot.send_message(ADMIN_ID, admin_cap, parse_mode="HTML")
        except Exception as e2:
            print(f"Text alert also failed for Order #{order_id}: {e2}")

def finalize_order(message, utr):
    user_id = message.from_user.id
    state = user_state.pop(user_id)
    order_id = str(len(bot_data["orders"]) + 1001)
    secret_token = str(random.randint(100000, 999999))
    username = message.from_user.username or "NoUsername"

    bot_data["orders"][order_id] = {
        "user_id": user_id,
        "username": username,
        "product": state["product"],
        "price": state["price"],
        "ref_id": state["ref_id"],
        "utr": utr,
        "photo_id": state["photo_id"],
        "status": "⏳ Under Verification",
        "code": None,
        "secret": secret_token
    }
    save_data(bot_data)

    bot.send_message(
        message.chat.id,
        f"✅ <b>Order Submitted</b>\n\n"
        f"🆔 <b>Order ID:</b> <code>#{order_id}</code>\n"
        f"📦 <b>Product:</b> {state['product']}\n"
        f"💰 <b>Price:</b> ₹{state['price']}.00\n"
        f"🔢 <b>UTR:</b> <code>{utr}</code>\n\n"
        f"⏳ <b>Payment is under verification.</b>\n"
        f"You will receive a message after the payment has been reviewed.",
        parse_mode="HTML",
        reply_markup=main_menu()
    )

    send_admin_alert(order_id, user_id, username, state["product"], state["price"], utr, state["photo_id"])

@bot.message_handler(commands=['admin'])
def check_pending_orders(message):
    if message.from_user.id != ADMIN_ID:
        return
    pending = {oid: o for oid, o in bot_data["orders"].items() if "Under Verification" in o["status"]}
    if not pending:
        bot.send_message(message.chat.id, "✅ No pending orders right now.")
        return
    for oid, o in pending.items():
        cap = (
            f"🔔 <b>Pending Order #{oid}</b>\n"
            f"👤 User: @{o['username']} (<code>{o['user_id']}</code>)\n"
            f"📦 Product: {o['product']}\n"
            f"💰 Amount: ₹{o['price']}\n"
            f"🔢 UTR: <code>{o['utr']}</code>\n\n"
            f"✅ Approve:\n<code>/deliver {oid} YOUR_REDEEM_CODE</code>\n"
            f"❌ Cancel:\n<code>/reject {oid}</code>"
        )
        try:
            bot.send_photo(message.chat.id, o["photo_id"], caption=cap, parse_mode="HTML")
        except Exception:
            bot.send_message(message.chat.id, cap, parse_mode="HTML")

@bot.message_handler(commands=['deliver'])
def deliver_order(message):
    if message.from_user.id != ADMIN_ID:
        return
    try:
        _, oid_raw, delivery_data = message.text.split(" ", 2)
        oid = oid_raw.replace("#", "").strip()
        order = bot_data["orders"].get(oid)
        if order:
            order["status"] = "✅ Completed"
            order["code"] = delivery_data.strip()
            if "secret" not in order:
                order["secret"] = str(random.randint(100000, 999999))
            save_data(bot_data)

            delivery_url = f"{BASE_URL}/delivery/{oid}/{order['secret']}"

            bot.send_message(
                order["user_id"],
                f"✅ <b>Payment Confirmed</b>\n\n"
                f"🆔 <b>Order:</b> #{oid}\n"
                f"📦 <b>Product:</b> {order['product']}\n"
                f"💰 <b>Price:</b> ₹{order['price']}.00\n\n"
                f"🎁 <b>Your digital product is ready.</b>\n"
                f"Thank you for your order! ❤️\n\n"
                f"🔗 <b>Delivery:</b>\n"
                f"<a href='{delivery_url}'>{delivery_url}</a>",
                parse_mode="HTML",
                disable_web_page_preview=True
            )
            bot.reply_to(message, f"✅ Order #{oid} delivered with White Page link!")
        else:
            bot.reply_to(message, "❌ Order ID not found.")
    except Exception:
        bot.reply_to(message, "Correct format: <code>/deliver 1001 CODE-1234</code>", parse_mode="HTML")

@bot.message_handler(commands=['reject'])
def reject_order(message):
    if message.from_user.id != ADMIN_ID:
        return
    try:
        _, oid_raw = message.text.split(" ", 1)
        oid = oid_raw.replace("#", "").strip()
        order = bot_data["orders"].get(oid)
        if order:
            order["status"] = "❌ Cancelled (Invalid Payment)"
            save_data(bot_data)
            bot.send_message(
                order["user_id"],
                f"❌ <b>Order Cancelled</b>\n\n"
                f"🆔 <b>Order ID:</b> <code>#{oid}</code>\n"
                f"📦 <b>Product:</b> {order['product']}\n\n"
                f"⚠️ Your payment could not be verified or invalid details were submitted. Please contact {SUPPORT_USERNAME} if you think this is a mistake.",
                parse_mode="HTML"
            )
            bot.reply_to(message, f"❌ Order #{oid} has been cancelled and customer notified.")
        else:
            bot.reply_to(message, "❌ Order ID not found.")
    except Exception:
        bot.reply_to(message, "Correct format: <code>/reject 1001</code>", parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text == "📦 My Orders")
def my_orders(message):
    lines = []
    for oid, o in bot_data["orders"].items():
        if o["user_id"] == message.from_user.id:
            if o.get("code"):
                delivery_url = f"{BASE_URL}/delivery/{oid}/{o.get('secret', '123456')}"
                link_part = f"\n🔗 <b>Delivery:</b> <a href='{delivery_url}'>Click here to view your code</a>"
            else:
                link_part = ""
            lines.append(
                f"🆔 <b>Order #{oid}</b>\n"
                f"📦 {o['product']} — <b>{o['status']}</b>{link_part}"
            )
    text = "\n\n".join(lines) if lines else "You don't have any orders yet."
    bot.send_message(message.chat.id, f"📦 <b>My Orders</b>\n\n{text}", parse_mode="HTML", disable_web_page_preview=True)

@bot.message_handler(func=lambda m: m.text == "ℹ️ How to Buy")
def how_to_buy(message):
    guide = (
        "ℹ️ <b>How to Buy</b>\n\n"
        "1️⃣ Tap <b>🛒 Buy Redeem Codes</b> or <b>🎁 Buy Gift Vouchers</b>.\n"
        "2️⃣ Select your product and value pack.\n"
        "3️⃣ Scan the QR code and pay the exact amount.\n"
        "4️⃣ Tap <b>📸 Upload Payment Screenshot</b> and send your screenshot + 12-digit UTR.\n"
        "5️⃣ Once verified, your code will be delivered automatically!"
    )
    bot.send_message(message.chat.id, guide, parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text == "💬 Support")
def support_info(message):
    bot.send_message(
        message.chat.id,
        f"💬 <b>Customer Support</b>\n\nNeed help with an order? Contact {SUPPORT_USERNAME}",
        parse_mode="HTML"
    )

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    bot.infinity_polling(skip_pending=True)
