import streamlit as st

st.set_page_config(page_title='Мій супер додаток', layout='wide')
st.title('Ласкаво просимоㄟ(≧◇≦)ㄏ')

tab1, tab2 = st.tabs(['°˖꒰১Про мене', "Мій інструмент⠀ິ໒꒱‧₊˚"])

with tab1:
    st.header('Знайомство з автором')
    st.title('⊹₊˚‧︵‿₊୨ᰔ୧₊‿︵‧˚₊⊹')

    col1,col2 = st.columns([1,2])

    with col1:
        st.image('https://img.magnific.com/free-vector/indian-girl-character-illustration-isolated_24911-115147.jpg?semt=ais_hybrid&w=740&q=80')

    with col2:
        st.subheader("Привіт, я майбутній художник")
        st.write("Я навчаюся у академії ШАГ")

        st.markdown("ִ ִֶָ🪽་ Мої інтереси:")
        st.write("🎼 Розробка ігор | 🎹 веб-дизайн| 💿 штучний інтелект")
        st.write ("꧁⎝ 𓆩༺✧༻𓆪 ⎠꧂")

        with st.container():
            st.info("Контакти для звьязку𓏲ּ𝄢")
            st.markdown('- Github: [ьій профіль]')
            st.markdown("-inst: [my inst] ()")

with tab2:
    st.header('꧁ঔৣ☬✞Calculator IMT✞☬ঔৣ꧂')
    st.write('Дізнайтеся чи в нормі ваша вага')
    
    col_input, col_result = st.columns(2)

    with col_input:
        weight = st.number_input('Enter your weight: ',
                                min_value=10.0,
                                max_value=200.0,
                                value=50.0,
                                step=0.5)
        height = st.number_input('Enter your height: ',
                                min_value=50.0,
                                max_value=250.0,
                                value=150.0,
                                step=1.0)

    with col_result:
        height_m = height/100
        bmi = weight / (height_m**2)

        st.subheader('Result:')
        st.metric(label="IMT", value=f'{bmi:.1f}')

        if bmi<18.5:
            st.warning("Недостатня вага`(*>﹏<*)′")
        elif 18.5 <= bmi <25.0:
            st.success("Нормальна вагаq(≧▽≦q)")
        else:
            st.error("Надмірна вага(´。＿。｀)")