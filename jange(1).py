# -*- coding: utf-8 -*-
import os
import json
import time
import random
from rubka import Robot
from rubka.context import Message
from rubka.keypad import ChatKeypadBuilder
#اگه بلد نیستی انگول نکن بعدا میای میگی خرابه
TOKEN = "ECDFI0RRLJFLFVWXJUVUUZPANBTNFMLNJZYFOMCVNJGHVEQFFOSRKYNWWCFKTBOC"
DATA_FILE = "ww_data.json"
bot = Robot(TOKEN)

COUNTRIES = ["آمریکا", "روسیه", "چین", "ایران", "آلمان", "فرانسه", "انگلیس", "ژاپن", "هند", "ترکیه", "عربستان", "مصر", "برزیل", "آرژانتین", "مکزیک", "کره جنوبی", "استرالیا", "کانادا", "ایتالیا", "اسپانیا", "پاکستان", "افغانستان", "عراق", "سوریه", "امارات", "قطر", "کویت", "اندونزی", "مالزی", "ویتنام"]

DATA = {"users": {}, "alliances": {}}

def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(DATA, f, ensure_ascii=False, indent=2)
    except:
        pass

def load_data():
    global DATA
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                DATA = json.load(f)
    except:
        DATA = {"users": {}, "alliances": {}}

load_data()

def start_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="start", text="شروع بازی"))
    return kb.build()

def main_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="inventory", text="موجودی"))
    kb.row(kb.button(id="build", text="ساخت نیرو"))
    kb.row(kb.button(id="attack", text="حمله"))
    kb.row(kb.button(id="shop", text="فروشگاه"))
    kb.row(kb.button(id="commanders", text="فرماندهان"))
    kb.row(kb.button(id="alliance", text="اتحادیه"))
    kb.row(kb.button(id="delete", text="حذف فرماندهی"))
    return kb.build()

def build_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="soldier", text="سرباز 50گوشت"))
    kb.row(kb.button(id="tank", text="تانک 100گ 50چ"))
    kb.row(kb.button(id="jet", text="جنگنده 100چ 20الماس"))
    kb.row(kb.button(id="back", text="بازگشت"))
    return kb.build()

def attack_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="attack_manual", text="حمله دستی"))
    kb.row(kb.button(id="attack_random", text="حمله شانسی"))
    kb.row(kb.button(id="back", text="بازگشت"))
    return kb.build()

def alliance_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="alliance_list", text="لیست اتحادیه"))
    kb.row(kb.button(id="alliance_create", text="ساخت اتحادیه"))
    kb.row(kb.button(id="alliance_join", text="پیوستن"))
    kb.row(kb.button(id="alliance_leave", text="خروج"))
    kb.row(kb.button(id="alliance_my", text="اتحادیه من"))
    kb.row(kb.button(id="back", text="بازگشت"))
    return kb.build()

def shop_menu():
    kb = ChatKeypadBuilder()
    kb.row(kb.button(id="buy_shield", text="سپر 50الماس"))
    kb.row(kb.button(id="convert", text="تبدیل الماس"))
    kb.row(kb.button(id="back", text="بازگشت"))
    return kb.build()

@bot.on_message()
def handler(bot_obj, message: Message):
    try:
        uid = str(message.chat_id)
        text = (message.text or "").strip()
        
        if not hasattr(message, '_state'):
            message._state = None
        
        if text == "/start":
            message.reply_keypad("به جنگ جهانی خوش آمدید", keypad=start_menu())
            return
        
        if text == "شروع بازی":
            if uid not in DATA["users"]:
                used_countries = [u.get("country") for u in DATA["users"].values()]
                available_countries = [c for c in COUNTRIES if c not in used_countries]
                country = random.choice(available_countries) if available_countries else random.choice(COUNTRIES)
                
                DATA["users"][uid] = {
                    "country": country,
                    "meat": 200,
                    "wood": 150,
                    "soldiers": 20,
                    "tanks": 0,
                    "jets": 0,
                    "diamonds": 100,
                    "score": 0,
                    "shield": 0,
                    "last_attack": 0,
                    "alliance": None
                }
                save_data()
            
            user = DATA["users"][uid]
            message.reply_keypad(f"کشور شما: {user['country']}", keypad=main_menu())
            return
        
        if uid not in DATA["users"]:
            message.reply_keypad("لطفا اول بازی رو شروع کن", keypad=start_menu())
            return
        
        user = DATA["users"][uid]
        
        if text == "موجودی":
            shield = "فعال" if user["shield"] > time.time() else "غیرفعال"
            alliance = user.get("alliance", "ندارد")
            msg = f"""موجودی:
کشور: {user['country']}
امتیاز: {user['score']}
اتحادیه: {alliance}

الماس: {user['diamonds']}
گوشت: {user['meat']}
چوب: {user['wood']}

سربازان: {user['soldiers']}
تانک: {user['tanks']}
جنگنده: {user['jets']}

سپر: {shield}"""
            message.reply_keypad(msg, keypad=main_menu())
            return
        
        if text == "ساخت نیرو":
            message.reply_keypad("ساخت نیرو:", keypad=build_menu())
            return
        
        if text == "سرباز 50گوشت":
            if user["meat"] >= 50:
                user["meat"] -= 50
                user["soldiers"] += 5
                save_data()
                message.reply_keypad("5 سرباز ساخته شد", keypad=build_menu())
            else:
                message.reply_keypad("گوشت کافی نیست", keypad=build_menu())
            return
        
        if text == "تانک 100گ 50چ":
            if user["meat"] >= 100 and user["wood"] >= 50:
                user["meat"] -= 100
                user["wood"] -= 50
                user["tanks"] += 1
                save_data()
                message.reply_keypad("تانک ساخته شد", keypad=build_menu())
            else:
                message.reply_keypad("منابع کافی نیست", keypad=build_menu())
            return
        
        if text == "جنگنده 100چ 20الماس":
            if user["wood"] >= 100 and user["diamonds"] >= 20:
                user["wood"] -= 100
                user["diamonds"] -= 20
                user["jets"] += 1
                save_data()
                message.reply_keypad("جنگنده ساخته شد", keypad=build_menu())
            else:
                message.reply_keypad("منابع کافی نیست", keypad=build_menu())
            return
        
        if text == "حمله":
            message.reply_keypad("نوع حمله:", keypad=attack_menu())
            return
        
        if text == "حمله دستی":
            message.reply("اسم کشور هدف:")
            message._state = "attack_manual"
            return
        
        if text == "حمله شانسی":
            now = time.time()
            if now - user.get("last_attack", 0) < 7200:
                remaining = 7200 - (now - user["last_attack"])
                hours = int(remaining // 3600)
                minutes = int((remaining % 3600) // 60)
                message.reply_keypad(f"{hours}ساعت {minutes}دقیقه صبر کن", keypad=main_menu())
                return
            
            targets = [tid for tid, t in DATA["users"].items() 
                      if tid != uid and t.get("shield", 0) < now]
            
            if not targets:
                message.reply_keypad("حریف پیدا نشد", keypad=main_menu())
                return
            
            target_uid = random.choice(targets)
            target = DATA["users"][target_uid]
            
            attack_power = user["soldiers"] + (user["tanks"] * 5) + (user["jets"] * 10)
            defense_power = target["soldiers"] + (target["tanks"] * 5) + (target["jets"] * 10)
            
            if attack_power > defense_power:
                loot_m = min(target["meat"], attack_power)
                loot_w = min(target["wood"], attack_power // 2)
                loot_d = min(target["diamonds"], attack_power // 20)
                
                user["meat"] += loot_m
                user["wood"] += loot_w
                user["diamonds"] += loot_d
                target["meat"] = max(0, target["meat"] - loot_m)
                target["wood"] = max(0, target["wood"] - loot_w)
                target["diamonds"] = max(0, target["diamonds"] - loot_d)
                score_gain = (loot_m + loot_w + loot_d * 10) // 10
                user["score"] += score_gain
                user["last_attack"] = now
                save_data()
                message.reply_keypad(f"حمله موفق به {target['country']}\nغارت: {loot_m}گ {loot_w}چ {loot_d}الماس\nامتیاز: +{score_gain}", keypad=main_menu())
            else:
                lost = min(user["soldiers"], random.randint(5, 15))
                user["soldiers"] -= lost
                user["last_attack"] = now
                save_data()
                message.reply_keypad(f"حمله شکست خورد\nتلفات: {lost} سرباز", keypad=main_menu())
            return
        
        if message._state == "attack_manual":
            target_country = text
            target_uid = None
            for tid, tuser in DATA["users"].items():
                if tuser.get("country", "").lower() == target_country.lower():
                    if tid == uid:
                        message.reply_keypad("نمیتوانی به خودت حمله کنی", keypad=main_menu())
                        message._state = None
                        return
                    target_uid = tid
                    break
            
            if not target_uid:
                message.reply_keypad("کشور پیدا نشد", keypad=main_menu())
                message._state = None
                return
            
            target = DATA["users"][target_uid]
            attack_power = user["soldiers"] + (user["tanks"] * 5) + (user["jets"] * 10)
            defense_power = target["soldiers"] + (target["tanks"] * 5) + (target["jets"] * 10)
            
            if attack_power > defense_power:
                loot_m = min(target["meat"], attack_power)
                loot_w = min(target["wood"], attack_power // 2)
                loot_d = min(target["diamonds"], attack_power // 20)
                
                user["meat"] += loot_m
                user["wood"] += loot_w
                user["diamonds"] += loot_d
                target["meat"] = max(0, target["meat"] - loot_m)
                target["wood"] = max(0, target["wood"] - loot_w)
                target["diamonds"] = max(0, target["diamonds"] - loot_d)
                score_gain = (loot_m + loot_w + loot_d * 10) // 10
                user["score"] += score_gain
                save_data()
                message.reply_keypad(f"حمله موفق به {target['country']}\nغارت: {loot_m}گ {loot_w}چ {loot_d}الماس\nامتیاز: +{score_gain}", keypad=main_menu())
            else:
                lost = min(user["soldiers"], random.randint(5, 15))
                user["soldiers"] -= lost
                save_data()
                message.reply_keypad(f"حمله شکست خورد\nتلفات: {lost} سرباز", keypad=main_menu())
            
            message._state = None
            return
        
        if text == "فرماندهان":
            commanders = list(DATA["users"].values())
            if not commanders:
                message.reply_keypad("هنوز فرماندهی نیست", keypad=main_menu())
                return
            
            commanders.sort(key=lambda x: x["score"], reverse=True)
            result = "کشورها:\n"
            for i, cmd in enumerate(commanders[:20], 1):
                result += f"{i}. {cmd['country']}\nامتیاز: {cmd['score']}\n\n"
            message.reply_keypad(result, keypad=main_menu())
            return
        
        if text == "اتحادیه":
            message.reply_keypad("اتحادیه:", keypad=alliance_menu())
            return
        
        if text == "لیست اتحادیه":
            if not DATA["alliances"]:
                message.reply_keypad("اتحادیه ای نیست", keypad=alliance_menu())
                return
            
            alliances = sorted(DATA["alliances"].items(), key=lambda x: x[1]["total_score"], reverse=True)
            result = "اتحادیه ها:\n"
            for i, (name, info) in enumerate(alliances, 1):
                creator = DATA["users"][info["creator"]]
                result += f"{i}. {name}\nسازنده: {creator['country']}\nاعضا: {len(info['members'])}\n\n"
            message.reply_keypad(result, keypad=alliance_menu())
            return
        
        if text == "ساخت اتحادیه":
            message.reply("اسم اتحادیه جدید (1000الماس):")
            message._state = "create_alliance"
            return
        
        if text == "پیوستن":
            message.reply("اسم اتحادیه:")
            message._state = "join_alliance"
            return
        
        if message._state == "create_alliance":
            if user["diamonds"] < 1000:
                message.reply_keypad("الماس کافی نیست", keypad=alliance_menu())
            elif text in DATA["alliances"]:
                message.reply_keypad("این نام قبلا انتخاب شده", keypad=alliance_menu())
            else:
                user["diamonds"] -= 1000
                user["alliance"] = text
                DATA["alliances"][text] = {
                    "creator": uid,
                    "members": [uid],
                    "created_at": int(time.time()),
                    "total_score": user["score"]
                }
                save_data()
                message.reply_keypad(f"اتحادیه {text} ساخته شد", keypad=alliance_menu())
            message._state = None
            return
        
        if message._state == "join_alliance":
            if text not in DATA["alliances"]:
                message.reply_keypad("اتحادیه پیدا نشد", keypad=alliance_menu())
            elif uid in DATA["alliances"][text]["members"]:
                message.reply_keypad("قبلا عضو این اتحادیه ای", keypad=alliance_menu())
            else:
                alliance = DATA["alliances"][text]
                alliance["members"].append(uid)
                user["alliance"] = text
                alliance["total_score"] += user["score"]
                save_data()
                message.reply_keypad(f"به اتحادیه {text} پیوستی", keypad=alliance_menu())
            message._state = None
            return
        
        if text == "خروج":
            if not user["alliance"]:
                message.reply_keypad("عضو اتحادیه نیستی", keypad=alliance_menu())
                return
            
            alliance_name = user["alliance"]
            alliance = DATA["alliances"][alliance_name]
            alliance["members"].remove(uid)
            alliance["total_score"] -= user["score"]
            user["alliance"] = None
            
            if uid == alliance["creator"]:
                for mid in alliance["members"]:
                    if mid in DATA["users"]:
                        DATA["users"][mid]["alliance"] = None
                del DATA["alliances"][alliance_name]
                message.reply_keypad("اتحادیه تو حذف شد", keypad=alliance_menu())
            else:
                if not alliance["members"]:
                    del DATA["alliances"][alliance_name]
                message.reply_keypad(f"از اتحادیه {alliance_name} خارج شدی", keypad=alliance_menu())
            save_data()
            return
        
        if text == "اتحادیه من":
            if not user["alliance"]:
                message.reply_keypad("عضو اتحادیه نیستی", keypad=alliance_menu())
                return
            
            alliance_name = user["alliance"]
            alliance = DATA["alliances"][alliance_name]
            creator = DATA["users"][alliance["creator"]]
            result = f"اتحادیه {alliance_name}\nسازنده: {creator['country']}\nاعضا: {len(alliance['members'])}\nاعضا:\n"
            for i, mid in enumerate(alliance["members"], 1):
                member = DATA["users"][mid]
                result += f"{i}. {member['country']}\n"
            message.reply_keypad(result, keypad=alliance_menu())
            return
        
        if text == "فروشگاه":
            message.reply_keypad("فروشگاه:", keypad=shop_menu())
            return
        
        if text == "سپر 50الماس":
            if user["diamonds"] >= 50:
                user["diamonds"] -= 50
                user["shield"] = time.time() + (6 * 3600)
                save_data()
                message.reply_keypad("سپر فعال شد", keypad=shop_menu())
            else:
                message.reply_keypad("الماس کافی نیست", keypad=shop_menu())
            return
        
        if text == "تبدیل الماس":
            message.reply("تعداد الماس برای تبدیل:")
            message._state = "convert_diamonds"
            return
        
        if message._state == "convert_diamonds" and text.isdigit():
            amount = int(text)
            if user["diamonds"] >= amount:
                user["diamonds"] -= amount
                user["meat"] += amount * 10
                user["wood"] += amount * 5
                save_data()
                message.reply_keypad(f"{amount} الماس تبدیل شد", keypad=shop_menu())
            else:
                message.reply_keypad("الماس کافی نیست", keypad=shop_menu())
            message._state = None
            return
        
        if text == "حذف فرماندهی":
            if uid in DATA["users"]:
                if user["alliance"] and user["alliance"] in DATA["alliances"]:
                    alliance = DATA["alliances"][user["alliance"]]
                    if uid in alliance["members"]:
                        alliance["members"].remove(uid)
                    if not alliance["members"]:
                        del DATA["alliances"][user["alliance"]]
                del DATA["users"][uid]
                save_data()
            message.reply_keypad("فرماندهی تو حذف شد", keypad=start_menu())
            return
        
        if text == "بازگشت":
            message.reply_keypad("منوی اصلی", keypad=main_menu())
            return
        
        message.reply_keypad("از منو استفاده کن", keypad=main_menu())
        
    except Exception as e:
        print(f"خطا: {e}")
        try:
            message.reply("خطا دوباره تلاش کن")
        except:
            pass

print("ربات فعال شد")
bot.run()