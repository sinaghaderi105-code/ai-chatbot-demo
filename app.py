import streamlit as st
import time

# تنظیمات ظاهری صفحه
st.set_page_config(page_title="دستیار هوشمند کسب‌وکار", page_icon="🤖")
st.title("🤖 دستیار هوشمند پاسخگوی خودکار")
st.write("این یک نسخه نمایشی است که می‌تواند به سوالات مشتریان شما به صورت آنی پاسخ دهد.")

# حفظ تاریخچه چت در جلسه جاری
if "messages" not in st.session_state:
    st.session_state.messages = []

# نمایش پیام‌های قبلی
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# دریافت ورودی کاربر
if prompt := st.chat_input("سوال خود را بپرسید..."):
    # نمایش پیام کاربر
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # تولید پاسخ (حالت دمو)
    with st.chat_message("assistant"):
        with st.spinner("در حال فکر کردن..."):
            time.sleep(1.5)  # شبیه‌سازی زمان فکر کردن
            
            # پاسخ‌های هوشمند بر اساس کلمات کلیدی
            if "موجود" in prompt or "قیمت" in prompt:
                answer = "✅ بله، این محصول در حال حاضر موجود است. هزینه ارسال برای سفارش‌های بالای ۵۰۰ هزار تومان رایگان و در غیر این صورت ۳۵ هزار تومان می‌باشد."
            elif "مرجوعی" in prompt or "تعویض" in prompt:
                answer = "🔄 شما تا ۷ روز پس از دریافت کالا، در صورتی که محصول استفاده نشده و پلمپ باشد، امکان مرجوعی یا تعویض دارید."
            elif "سلام" in prompt or "درود" in prompt:
                answer = "👋 سلام! خوش آمدید. چطور می‌توانم کمکتان کنم؟"
            else:
                answer = f"🤖 سوال شما درباره '{prompt}' دریافت شد. در نسخه نهایی و متصل به هوش مصنوعی، پاسخ دقیق و اختصاصی بر اساس اطلاعات کسب‌وکار شما به این سوال داده می‌شود."
            
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})