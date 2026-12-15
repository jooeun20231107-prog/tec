import streamlit as st

# 1. 페이지 설정 및 테마 정의
st.set_page_config(page_title="마음이 자라는 작은 마을", layout="centered")

# 2. 세션 상태 초기화 (데이터 보존)
if 'page' not in st.session_state:
    st.session_state.page = 'main'
if 'accessibility' not in st.session_state:
    st.session_state.accessibility = {
        'font_size': 'medium',
        'voice_on': True,
        'animation': True,
        'simple_mode': False
    }
if 'growth_level' not in st.session_state:
    st.session_state.growth_level = 0
if 'emotions' not in st.session_state:
    st.session_state.emotions = []
if 'stories' not in st.session_state:
    st.session_state.stories = []

# 3. 스타일 적용 (접근성 설정 반영)
font_size_map = {'small': '14px', 'medium': '18px', 'large': '24px'}
fs = font_size_map[st.session_state.accessibility['font_size']]

st.markdown(f"""
    <style>
    .stApp {{
        background-color: #FDFBF7; /* 크림색 */
        font-size: {fs};
    }}
    .main-card {{
        background-color: white;
        padding: 20px;
        border-radius: 20px;
        border: 2px solid #E0E7E1; /* 연한 녹색 */
        margin-bottom: 10px;
        text-align: center;
    }}
    .big-button {{
        display: block;
        width: 100%;
        padding: 20px;
        margin: 10px 0;
        font-size: 1.5rem !important;
        border-radius: 15px;
        border: none;
        background-color: #E8F0E5; /* 파스텔 그린 */
        color: #333;
        text-align: center;
        cursor: pointer;
    }}
    .big-button:hover {{
        background-color: #D1E2D0;
    }}
    .emotion-icon {{
        font-size: 50px;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- 함수 정의 ---
def navigate(page_name):
    st.session_state.page = page_name
    st.rerun()

# --- 메인 화면 로직 ---
if st.session_state.page == 'main':
    st.markdown("<h1 style='text-align: center; color: #7D9D81;'>🏡 마음이 자라는 작은 마을</h1>", unsafe_allow_html=True)
    st.image("https://img.freepik.com/free-vector/pixel-art-nature-landscape-background_23-2148872422.jpg", use_container_width=True) # 예시 픽셀 아트
    
    st.markdown("<p style='text-align: center; font-size: 1.2rem;'><b>오늘은 어떤 하루를 보내볼까?</b></p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌱 마음의 정원", use_container_width=True): navigate('garden')
        if st.button("🌳 이야기 숲", use_container_width=True): navigate('forest')
    with col2:
        if st.button("🎈 함께하는 광장", use_container_width=True): navigate('plaza')
        if st.button("🏠 나의 다락방", use_container_width=True): navigate('attic')
    
    st.markdown("---")
    if st.button("⚙️ 설정하기", use_container_width=True): navigate('settings')

# --- ① 마음의 정원 ---
elif st.session_state.page == 'garden':
    st.markdown("<h2 style='text-align: center;'>🌱 마음의 정원</h2>", unsafe_allow_html=True)
    st.write("지금 기분이 어떤가요? 그림을 눌러보세요.")
    
    emotions = [
        {"label": "햇빛 (좋아요)", "icon": "☀️", "color": "#FFF9C4"},
        {"label": "구름 (복잡해요)", "icon": "☁️", "color": "#F5F5F5"},
        {"label": "비 (속상해요)", "icon": "🌧️", "color": "#E3F2FD"},
        {"label": "무지개 (편안해요)", "icon": "🌈", "color": "#FCE4EC"}
    ]
    
    cols = st.columns(len(emotions))
    for i, emo in enumerate(emotions):
        with cols[i]:
            if st.button(f"{emo['icon']}\n{emo['label']}", key=f"emo_{i}", use_container_width=True):
                st.session_state.emotions.append(emo['label'])
                st.session_state.growth_level += 1
                st.success(f"{emo['icon']} 캐릭터가 당신을 안아주며 말해요: '오늘도 수고했어!'")
    
    if st.button("⬅️ 뒤로 가기", use_container_width=True): navigate('main')

# --- ② 이야기 숲 ---
elif st.session_state.page == 'forest':
    st.markdown("<h2 style='text-align: center;'>🌳 이야기 숲</h2>", unsafe_allow_html=True)
    st.image("https://img.freepik.com/free-vector/forest-landscape-concept_23-2148444543.jpg", use_container_width=True)
    
    st.markdown("""
    <div class='main-card'>
    <p><b>친구가 함께 놀자고 이야기했어. 어떻게 말하면 좋을까?</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    options = ["같이 놀자!", "지금은 혼자 있고 싶어.", "조금 있다가 놀자."]
    for opt in options:
        if st.button(opt, key=f"opt_{opt}", use_container_width=True):
            st.session_state.stories.append(opt)
            st.session_state.growth_level += 1
            st.info(f"'{opt}'라고 말했구나! 네 마음을 잘 전달했어. 👍")
            
    if st.button("⬅️ 뒤로 가기", use_container_width=True): navigate('main')

# --- ③ 함께하는 광장 ---
elif st.session_state.page == 'plaza':
    st.markdown("<h2 style='text-align: center;'>🎈 함께하는 광장</h2>", unsafe_allow_html=True)
    st.write("마을을 예쁘게 꾸며볼까요?")
    
    activities = ["🌸 꽃에 물 주기", "🏡 정원 꾸미기", "🎨 그림 완성하기"]
    for act in activities:
        if st.button(act, key=f"act_{act}", use_container_width=True):
            st.session_state.growth_level += 1
            st.balloons()
            st.success(f"와! {act} 활동을 완료했어요! 마을이 더 예뻐졌어요.")
            
    if st.button("⬅️ 뒤로 가기", use_container_width=True): navigate('main')

# --- ④ 나의 다락방 ---
elif st.session_state.page == 'attic':
    st.markdown("<h2 style='text-align: center;'>🏠 나의 다락방</h2>", unsafe_allow_html=True)
    st.write("오늘의 기록을 확인해 보세요.")
    
    st.markdown(f"""
    <div class='main-card'>
        <h3>✨ 나의 성장 기록</h3>
        <p>오늘 마을의 꽃이 <b>{st.session_state.growth_level}개</b> 피어났어요!</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.emotions:
        st.write("🌈 **오늘의 감정들:**")
        for e in st.session_state.emotions:
            st.write(f"- {e}")
            
    if st.button("⬅️ 뒤로 가기", use_container_width=True): navigate('main')

# --- ⑤ 설정 화면 ---
elif st.session_state.page == 'settings':
    st.markdown("<h2 style='text-align: center;'>⚙️ 설정하기</h2>", unsafe_allow_html=True)
    
    st.subheader("📢 음성 안내")
    st.session_state.accessibility['voice_on'] = st.checkbox("음성 안내 사용하기", value=st.session_state.accessibility['voice_on'])
    
    st.subheader("📏 글자 크기")
    size = st.radio("원하는 크기를 선택하세요", ["small", "medium", "large"], index=["small", "medium", "large"].index(st.session_state.accessibility['font_size']))
    st.session_state.accessibility['font_size'] = size
    
    st.subheader("🎨 화면 구성")
    st.session_state.accessibility['simple_mode'] = st.checkbox("그림 중심 화면 (간단하게)", value=st.session_state.accessibility['simple_mode'])

    if st.button("✅ 저장하고 나가기", use_container_width=True):
        st.rerun()
    
    if st.button("⬅️ 뒤로 가기", use_container_width=True): navigate('main')
