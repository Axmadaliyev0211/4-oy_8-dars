from telebot import TeleBot
from telebot.types import Message,BotCommand
from button import main_menu,school_btn,it_btn,ielts_btn

TOKEN="8450775948:AAG1rSiQkzdw_ynlqtrnbttmB932L1AB5bM"

bot=TeleBot(TOKEN)

bot.set_my_commands(
    [
        BotCommand('start', 'Botni ishga tushirish'),
        BotCommand('help', 'Yordam'),
        BotCommand('send', 'Yuborish'),
        BotCommand('movies', 'Kinolar royxati'),
        BotCommand('new', 'Treylerlar'),
        BotCommand('emoji', 'Animatsia')
    ]
)


@bot.message_handler(commands=["start"], chat_types=["private"])
def start(message: Message):
    chat_id=message.chat.id
    full_name=message.from_user.full_name
    bot.send_message(chat_id, f"Assalom alaykum {full_name} botga xush kelibsiz! ", reply_markup=main_menu())
    
    
    
@bot.message_handler(func=lambda message:message.text == "📚 Maktab darsliklari")
def reaction_school_btn(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "Maktab darsliklari!", reply_markup=school_btn())
    

@bot.message_handler(func=lambda message:message.text == "👨‍💻 IT Course")
def reaction_school_btn(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "IT kurslari!", reply_markup=it_btn())
    
    
    
@bot.message_handler(func=lambda message:message.text == "🗽 IELTS Course")
def reaction_school_btn(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "IELTS darslari!", reply_markup=ielts_btn())
    
    
@bot.message_handler(func=lambda message: "-sinf darsligi!" in message.text)
def reaction_darslik(message: Message):
    chat_id=message.chat.id
    
    class_number=message.text.split('-')[0][2:]

    if class_number=='1':
        with open("img/img1.jpg", "rb") as f:
            bot.send_photo(chat_id, f.read())
            
        with open("img/figma1.docx", "rb") as f:
            bot.send_document(chat_id, f.read())
            
    elif class_number=='2':
        with open("img/img2.png", "rb") as f:
            bot.send_photo(chat_id, f.read())
            
        with open("img/figma2.docx", "rb") as f:
            bot.send_document(chat_id, f.read())
            
    if class_number=='3':
        with open("img/img3.jpg", "rb") as f:
            bot.send_photo(chat_id, f.read())
            
        with open("img/2-testlash.docx", "rb") as f:
            bot.send_document(chat_id, f.read())
            
    if class_number=='4':
        with open("img/img4.jpg", "rb") as f:
            bot.send_photo(chat_id, f.read())
            
        with open("img/3-testlash.docx", "rb") as f:
            bot.send_document(chat_id, f.read())
            
            
            
@bot.message_handler(func=lambda message:message.text == "⬅️ortga")
def reaction_back_btn(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, "Asosiy menyu!", reply_markup=main_menu())
    
    
    
@bot.message_handler(commands=["help"])
def help(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, f"Yordam kerak bo'lsa adminga murojat Qiling: @xojiakbar_axmadaliyev")
    
@bot.message_handler(commands=["movies"])
def movies(message: Message):
    chat_id=message.chat.id
    bot.send_message(chat_id, f"Quyidagi kinolar bilan tanishib chiing")
    
@bot.message_handler(commands=["new"])
def new(message: Message):
    chat_id=message.chat.id
    bot.send_video(chat_id, 2760000)
    
@bot.message_handler(commands=["emoji"])
def emoji(message: Message):
    chat_id=message.chat.id
    bot.send_photo(chat_id, "AgACAgIAAxkBAANgaaB4Yx_q5sPMyWYgzORr2WQJj2QAAxlrG0I0AAFJXte1YuAdv2kBAAMCAANtAAM6BA")
    
@bot.message_handler(content_types=["photo"])
def ansver_content_types(message: Message):
    chat_id=message.chat.id
    photo=message.photo[-1]
    print(photo)
    bot.copy_message(chat_id, chat_id, message.message_id) 
    
    
@bot.message_handler(commands=["send1"])
def send_photo(messade: Message):
    chat_id=messade.chat.id
    with open("img/img.jfif", "rb") as f:
        bot.send_photo(chat_id, f.read(), caption="<b>Bu rasm </b>",parse_mode="html",has_spoiler=True)
    
bot.infinity_polling()