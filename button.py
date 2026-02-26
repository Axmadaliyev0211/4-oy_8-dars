from telebot.types import ReplyKeyboardMarkup,KeyboardButton

def main_menu():
    markup= ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1=KeyboardButton("👨‍💻 IT Course")
    btn2=KeyboardButton("🗽 IELTS Course")
    btn3=KeyboardButton("🌎 SAT Course")
    btn4=KeyboardButton('📚 Maktab darsliklari')
    markup.add(btn1, btn2, btn3, btn4)
    return markup


def it_btn():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("Python darslari")
    btn2=KeyboardButton("C++ darslari")
    btn3=KeyboardButton("Java darslari")
    btn4=KeyboardButton("Js darslari")
    back=KeyboardButton("⬅️ortga")
    markup.add(btn1,btn2,btn3,btn4,back)
    return markup


def ielts_btn():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("A1 lessons")
    btn2=KeyboardButton("A2 lessons")
    btn3=KeyboardButton("B1 lessons")
    btn4=KeyboardButton("B2 lessons")
    btn5=KeyboardButton("C1 lessons")
    btn6=KeyboardButton("C2 lessons")
    back=KeyboardButton("⬅️ortga")
    markup.add(btn1,btn2,btn3,btn4,btn5,btn6,back)
    return markup 

def school_btn():
    markup=ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1=KeyboardButton("📕 1-sinf darsligi!")
    btn2=KeyboardButton("📕 2-sinf darsligi!")
    btn3=KeyboardButton("📕 3-sinf darsligi!")
    btn4=KeyboardButton("📕 4-sinf darsligi!")
    btn5=KeyboardButton("📕 5-sinf darsligi!")
    btn6=KeyboardButton("📕 6-sinf darsligi!")
    btn7=KeyboardButton("📕 7-sinf darsligi!")
    btn8=KeyboardButton("📕 8-sinf darsligi!")
    btn9=KeyboardButton("📕 9-sinf darsligi!")
    btn10=KeyboardButton("📕 10-sinf darsligi!")
    btn11=KeyboardButton("📕 11-sinf darsligi!")
    back=KeyboardButton("⬅️ortga")
    markup.add(btn1,btn2,btn3,btn4,btn5,btn6,btn7,btn8,btn9,btn10,btn11,back)
    return markup