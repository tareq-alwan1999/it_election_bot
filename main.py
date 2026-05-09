from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# --- التوكن الجديد المستخرج من الصورة ---
TOKEN = '8199486141:AAH_oJRRooDYYwM8mpIdfIg7OUtJge0GMRU'

# 1. القائمة الرئيسية للتخصصات
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛡️ الأمن السيبراني", callback_data='cyber')],
        [InlineKeyboardButton("💻 علم الحاسوب (CS)", callback_data='cs')],
        [InlineKeyboardButton("📊 علم البيانات (DS)", callback_data='ds')],
        [InlineKeyboardButton("📊 نظم المعلومات (CIS)", callback_data='cis')],
        [InlineKeyboardButton("🤖 الذكاء الاصطناعي (AI)", callback_data='ai')],
        [InlineKeyboardButton("🏆 عن قائمة المجد", callback_data='about')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_text = (
        f"أهلاً بك يا {update.effective_user.first_name} في بوت مواد IT 🎓\n\n"
        "بصمة تقنية لخدمتكم.. اختر تخصصك للوصول للمواد والأسئلة:"
    )
    
    if update.message:
        await update.message.reply_text(welcome_text, reply_markup=reply_markup)
    else:
        await update.callback_query.edit_message_text(welcome_text, reply_markup=reply_markup)

# 2. معالجة اختيار المواد (الأمن السيبراني كمثال تفصيلي)
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == 'cyber':
        keyboard = [
            [InlineKeyboardButton("🔐 Software Security", callback_data='info_sw')],
            [InlineKeyboardButton("🌐 Web Security", callback_data='info_web')],
            [InlineKeyboardButton("💻 Operating Systems", callback_data='info_os')],
            [InlineKeyboardButton("🤖 AI / Data Mining", callback_data='info_ai_dm')],
            [InlineKeyboardButton("📐 Calculus / Statistics", callback_data='info_math')],
            [InlineKeyboardButton("🔙 رجوع", callback_data='back_main')]
        ]
        await query.edit_message_text("قسم الأمن السيبراني 🛡️\nاختر المادة المطلوبة:", reply_markup=InlineKeyboardMarkup(keyboard))
    
    # مثال للرد على مادة Software Security
    elif data == 'info_sw':
        text = "🛡️ **Software Security**\n\nسيتم إضافة أسئلة السنوات والملخصات هنا قريباً."
        keyboard = [[InlineKeyboardButton("🔙 رجوع", callback_data='cyber')]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif data == 'about':
        text = "🏆 **قائمة المجد**\n\nحيث يلتقي الطموح بالإنجاز. نحن هنا لخدمة طلاب كلية الـ IT وتوفير أفضل المصادر الدراسية."
        keyboard = [[InlineKeyboardButton("🔙 رجوع", callback_data='back_main')]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif data == 'back_main':
        await start(update, context)

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("البوت بدأ العمل بالتوكن الجديد... جربه الآن!")
    app.run_polling()