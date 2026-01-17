import streamlit as st
import pandas as pd
import random

# --- ตั้งค่าหน้าเว็บ ---
st.set_page_config(page_title="เกมเรียงประโยคและย่อหน้า (Final Score)",
                   page_icon="🧩", layout="wide")

# --- CSS ปรับแต่งปุ่มและกล่องผลลัพธ์ ---
st.markdown("""
<style>
    div.stButton > button:first-child {
        text-align: left;
        width: 100%;
        white-space: pre-wrap;
    }
    .result-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        font-size: 18px;
        line-height: 1.8;
        margin-bottom: 20px;
    }
    .score-box {
        padding: 15px;
        background-color: #e8f5e9;
        color: #1b5e20;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        font-size: 20px;
        margin-bottom: 15px;
        border: 1px solid #c8e6c9;
    }
    .giveup-box {
        padding: 15px;
        background-color: #ffebee;
        color: #b71c1c;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        font-size: 18px;
        margin-bottom: 15px;
        border: 1px solid #ffcdd2;
    }
    .final-score-card {
        padding: 30px;
        background-color: #fff8e1;
        color: #f57f17;
        border-radius: 15px;
        text-align: center;
        border: 2px dashed #ffb300;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA SETS (ข้อมูล)
# ==========================================

DATA_TAB1 = [
    {
        "id": 1,
        "split_text": "หิ่งห้อยเป็นแมลงปีกแข็งขนาดเล็กหรือขนาดกลางในวงศ์แลมพายริดี (Lampyridae)|ลำตัวมีลักษณะยาวรี เป็นด้วงที่มีลำตัวตัวอ่อนและปีกอ่อน|เมื่อตัวเต็มวัยจะมีปีกแข็งเช่นเดียวกับแมลงเต่าทอง|แต่ต่างกันตรงที่หิ่งห้อยมีปีกแข็งเพียงคู่เดียว แต่แมลงเต่าทองจะมีปีกอ่อนซ้อนอยู่กับปีกแข็งด้วย|หิ่งห้อยเพศผู้ลำตัวยาวตั้งแต่ ๔-๒๕ มิลลิเมตร ส่วนเพศเมียมีทั้งชนิดที่มีปีกและไม่มีปีก|หิ่งห้อยเพศเมียที่เป็นตัวหนอน (ไม่มีปีก) อาจมีลำตัวยาวถึง ๑๐๐ มิลลิเมตร"
    },
    {
        "id": 2,
        "split_text": "หิ่งห้อยมีความมหัศจรรย์และมีประโยชน์แก่มนุษย์และธรรมชาติหลายประการ แต่ปัจจุบัน หิ่งห้อยได้ลดจำนวนลงอย่างมาก|ผลการสำรวจทางวิทยาศาสตร์พบว่า ประชากรหิ่งห้อยทั่วโลกซึ่งมีอยู่ราว ๒,๐๐๐ สายพันธุ์กำลังลดลงอย่างน่าเป็นห่วง|โดยเฉพาะในพื้นที่ประเทศไทย ประชากรหิ่งห้อยมีจำนวนลดลงถึงร้อยละ ๗๐ ในช่วงเวลาเพียง ๓ ปี สาเหตุเกิดจากการที่หิ่งห้อยสูญเสียที่อยู่อาศัยที่เหมาะสม และได้รับผลกระทบจากยากำจัดศัตรูพืชในพื้นที่การเกษตร|นอกจากนี้ มลพิษทางแสงก็ส่งผลกระทบต่อการสืบพันธุ์ของหิ่งห้อยด้วย|มีงานวิจัยที่ศึกษาพบว่า แสงไฟส่องสว่างในเวลากลางคืนรบกวนสัญชาตญาณการสืบพันธุ์ของหิ่งห้อย|เนื่องจากหิ่งห้อยใช้การกะพริบแสงหาคู่ เมื่อมีแสงไฟสว่างจะรบกวนการผสมพันธุ์ของหิ่งห้อย|ทำให้หิ่งห้อยหาคู่ไม่เจอ หรือใช้เวลาจับคู่ช้ากว่าปกติ และหิ่งห้อยตัวเมียจะไม่ยอมผสมพันธุ์หากมีแสงสว่างมากเกินไป"
    },
    {
        "id": 3,
        "split_text": "หิ่งห้อยเป็นสัตว์ที่มีความมหัศจรรย์ คือ มีแสงสว่างในตัวเอง เป็นแสงสีเหลืองอมเขียว ไม่มีความร้อน มองเห็นรู้สึกเย็นตา|แสงสว่างดังกล่าวนี้เกิดจากสารลูซิเฟอริน (Luciferin) ซึ่งหิ่งห้อยผลิต ทำปฏิกิริยาเคมีกับออกซิเจนบริเวณหลอดลมของหิ่งห้อย จนเกิดเป็นแสงกะพริบขึ้น|แสงดังกล่าวทำหน้าที่เป็นเครื่องมือสื่อสารในการหาคู่|กล่าวคือ เมื่อถึงฤดูผสมพันธุ์ หิ่งห้อยเพศผู้จะบินกะพริบแสงเหนือพุ่มไม้เตี้ย ๆ หรือจับบริเวณกอหญ้าเพื่อดึงดูดความสนใจจากเพศเมีย|หากเพศเมียเกิดความสนใจ ต้องการจะผสมพันธุ์ด้วย ก็จะกะพริบแสงเป็นจังหวะช้า ๆ เพื่อเป็นสัญญาณตอบรับ|ด้วยเหตุนี้ การกะพริบแสงของหิ่งห้อยจึงมีความสัมพันธ์กับจำนวนประชากรหิ่งห้อย|มีข้อสันนิษฐานว่า เหตุที่พบหิ่งห้อยบางชนิดมากกว่าชนิดอื่นในพื้นที่เดียว เป็นเพราะหิ่งห้อยชนิดนั้นมีช่วงของแสงและกะพริบแสงชัดเจนกว่าหิ่งห้อยชนิดอื่น ๆ จึงมีโอกาสพบเจอคู่และสืบพันธุ์ได้มากกว่า"
    }
]

DATA_TAB2_FIREFLY = [
    "“หิ่งห้อยนับร้อยนับพัน ส่องแสงระยิบระยับกัน” เนื้อความส่วนหนึ่งจากบทเพลง “นิทานหิ่งห้อย” กล่าวถึงคุณลักษณะพิเศษของหิ่งห้อย คือ การมีแสงสว่างในตัวเอง แสงสว่างในหิ่งห้อยเกิดขึ้นได้อย่างไร และนอกจากความ “มหัศจรรย์” ข้อนี้แล้ว แมลงจิ๋วชนิดนี้ยังมีความมหัศจรรย์อื่น ๆ อย่างไรบ้าง จะขออธิบายดังต่อไปนี้",
    "หิ่งห้อยเป็นแมลงปีกแข็งขนาดเล็กหรือขนาดกลางในวงศ์แลมพายริดี (Lampyridae) ลำตัวมีลักษณะยาวรี เป็นด้วงที่มีลำตัวตัวอ่อนและปีกอ่อน เมื่อตัวเต็มวัยจะมีปีกแข็งเช่นเดียวกับแมลงเต่าทอง แต่ต่างกันตรงที่หิ่งห้อยมีปีกแข็งเพียงคู่เดียว แต่แมลงเต่าทองจะมีปีกอ่อนซ้อนอยู่กับปีกแข็งด้วย หิ่งห้อยเพศผู้ลำตัวยาวตั้งแต่ ๔-๒๕ มิลลิเมตร ส่วนเพศเมียมีทั้งชนิดที่มีปีกและไม่มีปีก หิ่งห้อยเพศเมียที่เป็นตัวหนอน (ไม่มีปีก) อาจมีลำตัวยาวถึง ๑๐๐ มิลลิเมตร",
    "หิ่งห้อยเป็นสัตว์ที่มีความมหัศจรรย์คือ มีแสงสว่างในตัวเอง เป็นแสงสีเหลืองอมเขียว ไม่มีความร้อน มองเห็นรู้สึกเย็นตา แสงสว่างดังกล่าวนี้เกิดจากสารลูซิเฟอริน (Luciferin) ซึ่งหิ่งห้อยผลิต ทำปฏิกิริยาเคมีกับออกซิเจนบริเวณหลอดลมของหิ่งห้อย จนเกิดเป็นแสงกะพริบขึ้น แสงดังกล่าวทำหน้าที่เป็นเครื่องมือสื่อสารในการหาคู่ กล่าวคือ เมื่อถึงฤดูผสมพันธุ์ หิ่งห้อยเพศผู้จะบินกะพริบแสงเหนือพุ่มไม้เตี้ย ๆ หรือจับบริเวณกอหญ้าเพื่อดึงดูดความสนใจจากเพศเมีย หากเพศเมียเกิดความสนใจ ต้องการจะผสมพันธุ์ด้วย ก็จะกะพริบแสงเป็นจังหวะช้า ๆ เพื่อเป็นสัญญาณตอบรับ ด้วยเหตุนี้ การกะพริบแสงของหิ่งห้อยจึงมีความสัมพันธ์กับจำนวนประชากรหิ่งห้อย มีข้อสันนิษฐานว่า เหตุที่พบหิ่งห้อยบางชนิดมากกว่าชนิดอื่นในพื้นที่เดียว เป็นเพราะหิ่งห้อยชนิดนั้นมีช่วงของแสงและกะพริบแสงชัดเจนกว่าหิ่งห้อยชนิดอื่น ๆ จึงมีโอกาสพบเจอคู่และสืบพันธุ์ได้มากกว่า",
    "ความ “มหัศจรรย์” ในฐานะที่เป็นแมลงที่มีแสงสว่างในตัวเองทำให้เกิดความเชื่อและเรื่องเล่าเกี่ยวแก่หิ่งห้อยในวัฒนธรรมต่าง ๆ มากมาย เช่น ชาวอินโดนีเซียบนเกาะ Nias เชื่อว่า ผู้ป่วยที่ใกล้เสียชีวิต วิญญาณจะออกจากร่างเป็นหิ่งห้อย หมอผีที่รักษาคนป่วยจึงไล่ตามจับหิ่งห้อยมาวางที่หน้าผากคนป่วย แล้วสวดมนตร์ขอให้ผู้ป่วยมีสุขภาพดี ประวัติศาสตร์จีนมีเรื่องเล่าว่า ครอบครัวของ Che Yin ในวัยเด็กมีฐานะยากจนมาก มารดาไม่มีเงินซื้อตะเกียงให้เขาอ่านหนังสือ จึงต้องจับหิ่งห้อยใส่ขวดเพื่ออาศัยแสงจากหิ่งห้อยเรียนหนังสือในเวลากลางคืน ส่วนคนญี่ปุ่นนับถือหิ่งห้อยว่าเป็นวิญญาณของนักรบผู้กล้าหาญที่ได้เสียสละชีพเพื่อชาติ ดังนั้น คนญี่ปุ่นจึงปล่อยให้หิ่งห้อยบินไปมาโดยไม่รบกวน นอกจากนี้ คนโบราณยังมีความเชื่อว่า หากแสงหิ่งห้อยเข้าตาจะทำให้ตาบอด หรือหากหิ่งห้อยบินเข้าบ้านใคร ในวันรุ่งขึ้นบ้านนั้นจะมีคนตาย หรือมีคนเกิดหนึ่งคน หรือมิฉะนั้นก็จะมีเพื่อนเก่ามาเยี่ยมเยือนในอีกไม่นาน",
    "ด้วยเหตุที่หิ่งห้อยกะพริบแสงหาคู่ในเวลากลางคืน เมื่อรวมกันเป็นหมู่ใหญ่จึงทำให้เกิดความสวยงามแก่ผู้พบเห็น ดังนั้น พื้นที่ซึ่งพบหิ่งห้อยมากจึงสามารถพัฒนาเป็นแหล่งท่องเที่ยวเชิงนิเวศ สร้างรายได้แก่คนในชุมชนได้ นอกจากนี้ หิ่งห้อยยังมีความ “มหัศจรรย์” ต่อมนุษย์และสิ่งแวดล้อมอีกหลายประการ ประการแรกคือ หิ่งห้อยช่วยลดปริมาณหอยที่เป็นพาหะนำโรคและความเสี่ยงที่โรคพยาธิจะแพร่สู่มนุษย์ เพราะหิ่งห้อยในระยะตัวหนอนจะกินหอยบางชนิดที่เป็นพาหะนำโรคบางชนิดมาสู่มนุษย์ โดยเฉพาะโรคพยาธิต่าง ๆ ประการต่อมา หิ่งห้อยทั้งในระยะตัวอ่อนและระยะตัวเต็มวัย จัดเป็นเป็นผู้ล่าในระบบนิเวศ ทำให้เกิดสมดุลของสัตว์ต่าง ๆ ในระบบนิเวศ ปริมาณหิ่งห้อยยังเป็นดัชนีชี้วัดความสะอาดของแหล่งน้ำในระบบนิเวศ เนื่องจากหิ่งห้อยจะอาศัยบริเวณแหล่งน้ำหรือพื้นที่ชุ่มน้ำที่มีความสะอาดสูง นอกจากนี้ สารลูซิเฟอรินของหิ่งห้อยยังสามารถนำมาสกัดเพื่อผลิตเป็นตัวบ่งชี้ (marker) เพื่อยืนยันผลการตัดต่อสารพันธุกรรมได้อีกด้วย",
    "จะเห็นได้ว่า หิ่งห้อยมีความมหัศจรรย์และมีประโยชน์แก่มนุษย์และธรรมชาติหลายประการ แต่ปัจจุบัน หิ่งห้อยได้ลดจำนวนลงอย่างมาก ผลการสำรวจทางวิทยาศาสตร์พบว่า ประชากรหิ่งห้อยทั่วโลกซึ่งมีอยู่ราว ๒,๐๐๐ สายพันธุ์กำลังลดลงอย่างน่าเป็นห่วง โดยเฉพาะในพื้นที่ประเทศไทย ประชากรหิ่งห้อยมีจำนวนลดลงถึงร้อยละ ๗๐ ในช่วงเวลาเพียง ๓ ปี สาเหตุเกิดจากการที่หิ่งห้อยสูญเสียที่อยู่อาศัยที่เหมาะสม และได้รับผลกระทบจากยากำจัดศัตรูพืชในพื้นที่การเกษตร นอกจากนี้ มลพิษทางแสงก็ส่งผลกระทบต่อการสืบพันธุ์ของหิ่งห้อยด้วย มีงานวิจัยที่ศึกษาพบว่า แสงไฟส่องสว่างในเวลากลางคืนรบกวนสัญชาตญาณการสืบพันธุ์ของหิ่งห้อย เนื่องจากหิ่งห้อยใช้การกะพริบแสงหาคู่ เมื่อมีแสงไฟสว่างจะรบกวนการผสมพันธุ์ของหิ่งห้อย ทำให้หิ่งห้อยหาคู่ไม่เจอ หรือใช้เวลาจับคู่ช้ากว่าปกติ และหิ่งห้อยตัวเมียจะไม่ยอมผสมพันธุ์หากมีแสงสว่างมากเกินไป",
    "ด้วยเหตุนี้ จึงควรมีการอนุรักษ์หิ่งห้อยมิให้ลดจำนวนลงไปมากกว่านี้ด้วยการรักษาสภาพแวดล้อมให้เหมาะสมแก่หิ่งห้อย ได้แก่ จัดสวนให้มีต้นไม้ หญ้า หรือพุ่มไม้ ให้เป็นที่อาศัยของหิ่งห้อย หลีกเลี่ยงการใช้สารเคมีและยาฆ่าแมลง ไม่กำจัดหนอนหรือหอยทากซึ่งเป็นอาหารของตัวอ่อนหิ่งห้อยจนหมด และลดการใช้แสงสว่างที่ไม่จำเป็น",
    "ตราบใดที่มนุษย์ช่วยกันรักษาสภาพแวดล้อม ตราบนั้น “หิ่งห้อยนับร้อยนับพัน” จะยังคง “ส่องแสงระยิบระยับ” สร้างความ “มหัศจรรย์” แก่มนุษยชาติและโลกใบนี้ไปตราบนานเท่านาน"
]

# ==========================================
# CORE GAME ENGINE (ระบบเกมหลัก)
# ==========================================


def run_game_engine(items_to_sort, key_prefix, scoring_mode="sentence", display_mode="inline", on_complete=None):
    """
    scoring_mode: 'sentence' (คิดคะแนน 5,4,3,2,1) หรือ 'paragraph' (เต็ม 10 ลบตามผิด)
    """

    # --- State Management Keys ---
    k_shuffled = f"{key_prefix}_shuffled"
    k_selection = f"{key_prefix}_selection"
    k_submitted = f"{key_prefix}_submitted"
    k_feedback = f"{key_prefix}_feedback"
    k_attempts = f"{key_prefix}_attempts"      # นับจำนวนครั้งที่กดตรวจคำตอบ
    k_score = f"{key_prefix}_score"            # เก็บคะแนนของข้อนี้

    # --- Initialize State ---
    if k_shuffled not in st.session_state:
        options = list(enumerate(items_to_sort))
        random.shuffle(options)
        st.session_state[k_shuffled] = options
        st.session_state[k_selection] = []
        st.session_state[k_submitted] = False
        st.session_state[k_feedback] = ""
        st.session_state[k_attempts] = 0
        st.session_state[k_score] = 0

    # --- Actions ---
    def select_item(btn_idx):
        st.session_state[k_selection].append(btn_idx)

    def reset_selection():
        st.session_state[k_selection] = []
        st.session_state[k_submitted] = False
        st.session_state[k_feedback] = ""

    def surrender():
        st.session_state[k_submitted] = True
        st.session_state[k_feedback] = "surrendered"
        st.session_state[k_score] = 0

    def check_answer():
        st.session_state[k_attempts] += 1
        st.session_state[k_submitted] = True

        user_order_indices = [
            st.session_state[k_shuffled][btn_idx][0]
            for btn_idx in st.session_state[k_selection]
        ]
        correct_order_indices = list(range(len(st.session_state[k_shuffled])))

        # -----------------------------------------------------------
        # SCORING LOGIC
        # -----------------------------------------------------------
        if user_order_indices == correct_order_indices:
            st.session_state[k_feedback] = "correct"

            if scoring_mode == "sentence":
                attempts = st.session_state[k_attempts]
                if attempts == 1:
                    st.session_state[k_score] = 5
                elif attempts == 2:
                    st.session_state[k_score] = 4
                elif attempts == 3:
                    st.session_state[k_score] = 3
                elif attempts == 4:
                    st.session_state[k_score] = 2
                else:
                    st.session_state[k_score] = 1

            elif scoring_mode == "paragraph":
                st.session_state[k_score] = 10

        else:
            st.session_state[k_feedback] = "incorrect"

            if scoring_mode == "paragraph":
                errors = 0
                for u, c in zip(user_order_indices, correct_order_indices):
                    if u != c:
                        errors += 1
                st.session_state[k_score] = max(0, 10 - errors)
            else:
                st.session_state[k_score] = 0

    # --- UI Layout ---
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("ตัวเลือก (คลิกเพื่อเลือก)")
        shuffled_options = st.session_state[k_shuffled]

        # แสดงคะแนน
        if st.session_state[k_submitted]:
            feedback = st.session_state[k_feedback]
            score = st.session_state[k_score]

            if feedback == "correct":
                st.markdown(
                    f"<div class='score-box'>🎉 ยินดีด้วย! คุณทำถูกต้อง <br>ได้รับคะแนน: {score} คะแนน</div>", unsafe_allow_html=True)
            elif feedback == "surrendered":
                st.markdown(
                    f"<div class='giveup-box'>🏳️ คุณยอมแพ้ <br>ได้รับคะแนน: 0 คะแนน</div>", unsafe_allow_html=True)
            elif feedback == "incorrect" and scoring_mode == "paragraph":
                st.markdown(
                    f"<div class='score-box'>⚠️ เรียงยังไม่ถูกเป๊ะ <br>คะแนนปัจจุบัน: {score} / 10</div>", unsafe_allow_html=True)

        for i, (original_idx, text) in enumerate(shuffled_options):
            is_picked = i in st.session_state[k_selection]
            is_locked = st.session_state[k_submitted] and st.session_state[k_feedback] in [
                "correct", "surrendered"]

            if is_picked:
                st.info(f"✅ เลือกแล้ว")
            else:
                st.button(text, key=f"{key_prefix}_btn_{i}", on_click=select_item, args=(
                    i,), disabled=is_locked)

    with col2:
        st.subheader("ผลลัพธ์ที่คุณเรียง")

        if st.session_state[k_submitted] and st.session_state[k_feedback] == "surrendered":
            st.warning("🔻 เฉลยลำดับที่ถูกต้อง:")
            correct_items = sorted(
                st.session_state[k_shuffled], key=lambda x: x[0])
            display_list = [item[1] for item in correct_items]
        else:
            display_list = []
            for btn_idx in st.session_state[k_selection]:
                txt = st.session_state[k_shuffled][btn_idx][1]
                display_list.append(txt)

        # --- Display Text ---
        colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728",
                  "#9467bd", "#8c564b", "#e377c2", "#7f7f7f"]
        html_code = "<div class='result-box'>"
        for idx, txt in enumerate(display_list):
            color = colors[idx % len(colors)]
            if display_mode == "block":
                html_code += f"<p style='color:{color}; margin-bottom: 15px;'>{txt}</p>"
            else:
                html_code += f"<span style='color:{color}; font-weight:bold;'>{txt}</span> "
        html_code += "</div>"

        if not display_list:
            st.info("...ยังไม่ได้เลือกข้อความ...")
        else:
            st.markdown(html_code, unsafe_allow_html=True)

        # --- Controls ---
        st.write("")
        c1, c2, c3 = st.columns(3)
        game_ended = st.session_state[k_submitted] and st.session_state[k_feedback] in [
            "correct", "surrendered"]

        with c1:
            if not game_ended:
                if st.button("ตรวจคำตอบ", type="primary", key=f"{key_prefix}_submit"):
                    if len(st.session_state[k_selection]) == len(st.session_state[k_shuffled]):
                        check_answer()
                        st.rerun()
                    else:
                        st.warning("กรุณาเลือกให้ครบทุกส่วน")
        with c2:
            if not game_ended:
                if st.button("เรียงใหม่ (Reset)", key=f"{key_prefix}_reset"):
                    reset_selection()
                    st.rerun()
        with c3:
            if not game_ended:
                if st.button("🏳️ ยอมแพ้", key=f"{key_prefix}_giveup"):
                    surrender()
                    st.rerun()

        # --- Show Next Button when Finished ---
        if st.session_state[k_submitted]:
            if st.session_state[k_feedback] in ["correct", "surrendered"]:
                if on_complete:
                    on_complete()  # Show Next Button

            elif st.session_state[k_feedback] == "incorrect":
                st.error(
                    f"❌ ยังไม่ถูกนะ (พยายามครั้งที่ {st.session_state[k_attempts]})")
                if scoring_mode == "paragraph":
                    st.info(
                        "ลองกด Reset เพื่อเรียงใหม่ให้ถูกต้องเพื่อให้ได้คะแนนเต็ม")

# ==========================================
# MAIN APP
# ==========================================


st.title("🧩 เกมเรียงร้อยถ้อยความ 🧩")

tab1, tab2, tab3 = st.tabs(
    ["1. ฝึกเรียงประโยค", "2. ฝึกเรียงย่อหน้า", "3. อัปโหลดไฟล์เอง"])

# --- TAB 1: ฝึกเรียงประโยค ---
with tab1:
    st.header("แบบฝึกหัดที่ 1: เรียงประโยคในแต่ละย่อหน้าให้ถูกต้องและสมบูรณ์")
    st.caption("กติกา: ตอบถูกตั้งแต่ครั้งแรก (5 คะแนน) | ตอบถูกในครั้งที่ 2 (4 คะแนน) | ตอบถูกในครั้งที่ 3 (3 คะแนน) | ตอบถูกในครั้งที่ 4 (2 คะแนน) | ตอบถูกตั้งแต่ครั้งที่ 5 ขึ้นไป (1 คะแนน) | ยอมแพ้ (0 คะแนน)")

    # Init Tab 1 Variables
    if 'tab1_q_index' not in st.session_state:
        st.session_state.tab1_q_index = 0
    if 'tab1_total_score' not in st.session_state:
        st.session_state.tab1_total_score = 0

    current_idx = st.session_state.tab1_q_index

    if current_idx < len(DATA_TAB1):
        item = DATA_TAB1[current_idx]
        sentences = [s.strip()
                     for s in item['split_text'].split('|') if s.strip()]

        st.markdown(f"**ข้อที่ {current_idx + 1} / {len(DATA_TAB1)}**")
        st.write(f"คะแนนสะสม: {st.session_state.tab1_total_score}")

        def next_q_tab1():
            if st.button("ไปยังข้อถัดไป >>", type="primary"):
                # Accumulate Score before moving
                q_key_score = f"tab1_q_{current_idx}_score"
                this_q_score = st.session_state.get(q_key_score, 0)
                st.session_state.tab1_total_score += this_q_score

                # Move next
                st.session_state.tab1_q_index += 1
                st.rerun()

        run_game_engine(
            items_to_sort=sentences,
            key_prefix=f"tab1_q_{current_idx}",
            scoring_mode="sentence",
            display_mode="inline",
            on_complete=next_q_tab1
        )
    else:
        # --- SHOW TOTAL SCORE ---
        if 'tab1_finished_shown' not in st.session_state:
            st.balloons()
            st.session_state.tab1_finished_shown = True

        st.success("🎉 ทำครบทุกข้อในส่วนนี้แล้ว!")

        max_possible_score = len(DATA_TAB1) * 5
        final_score = st.session_state.tab1_total_score

        st.markdown(f"""
        <div class="final-score-card">
            <h1>คะแนนรวมของคุณ</h1>
            <div style="font-size: 48px; font-weight: bold;">{final_score} / {max_possible_score}</div>
            <p>ยอดเยี่ยมมาก! ฝึกฝนต่อไปนะ</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("เริ่มทำส่วนนี้ใหม่ (รีเซ็ตคะแนน)"):
            st.session_state.tab1_q_index = 0
            st.session_state.tab1_total_score = 0

            keys_to_clear = [
                k for k in st.session_state.keys() if k.startswith("tab1_q_")]
            for k in keys_to_clear:
                del st.session_state[k]

            if 'tab1_finished_shown' in st.session_state:
                del st.session_state.tab1_finished_shown
            st.rerun()

# --- TAB 2: ฝึกเรียงย่อหน้า ---
with tab2:
    st.header("แบบฝึกหัดที่ 2: เรียงย่อหน้าต่าง ๆ ในบทความให้ถูกต้องและสมบูรณ์")
    st.caption("กติกา: คะแนนเต็ม 10 คะแนน (ลบ 1 คะแนน ต่อ 1 ย่อหน้าที่ผิดตำแหน่ง)")

    run_game_engine(
        items_to_sort=DATA_TAB2_FIREFLY,
        key_prefix="tab2_firefly",
        scoring_mode="paragraph",
        display_mode="block",
        on_complete=None
    )

# --- TAB 3: อัปโหลดไฟล์เอง ---
with tab3:
    st.header("โหลดไฟล์โจทย์ของคุณเอง")

    uploaded_file = st.file_uploader("เลือกไฟล์ CSV", type=['csv'])

    def load_data(uploaded_file):
        try:
            df = pd.read_csv(uploaded_file, encoding='utf-8')
            if len(df.columns) < 3:
                st.error("รูปแบบไฟล์ไม่ถูกต้อง")
                return None
            df.columns = ['id', 'full_text', 'split_text']
            return df
        except Exception as e:
            st.error(f"เกิดข้อผิดพลาดในการอ่านไฟล์: {e}")
            return None

    if 'tab3_data' not in st.session_state:
        st.session_state.tab3_data = None
    if 'tab3_q_index' not in st.session_state:
        st.session_state.tab3_q_index = 0
    # NEW: Init Score for Tab 3
    if 'tab3_total_score' not in st.session_state:
        st.session_state.tab3_total_score = 0

    if uploaded_file is not None:
        df = load_data(uploaded_file)
        if df is not None:
            st.session_state.tab3_data = df

    if st.session_state.tab3_data is not None:
        df = st.session_state.tab3_data
        idx = st.session_state.tab3_q_index

        if idx < len(df):
            row = df.iloc[idx]
            sentences = str(row['split_text']).split('|')
            sentences = [s.strip() for s in sentences if s.strip()]

            st.markdown(f"**ข้อที่ {idx + 1} / {len(df)} (จากไฟล์อัปโหลด)**")
            # NEW: Show Score
            st.write(f"คะแนนสะสม: {st.session_state.tab3_total_score}")

            def next_q_tab3():
                if st.button("ไปยังข้อถัดไป >>", type="primary", key="tab3_next"):
                    # NEW: Accumulate Score
                    q_key_score = f"tab3_q_{idx}_score"
                    this_q_score = st.session_state.get(q_key_score, 0)
                    st.session_state.tab3_total_score += this_q_score

                    st.session_state.tab3_q_index += 1
                    st.rerun()

            run_game_engine(
                items_to_sort=sentences,
                key_prefix=f"tab3_q_{idx}",
                scoring_mode="sentence",
                display_mode="inline",
                on_complete=next_q_tab3
            )
        else:
            # NEW: Final Score for Tab 3
            if 'tab3_finished_shown' not in st.session_state:
                st.balloons()
                st.session_state.tab3_finished_shown = True

            st.success("🎉 ทำครบทุกข้อในไฟล์แล้ว!")

            # Calculate Score
            max_possible_score = len(df) * 5
            final_score = st.session_state.tab3_total_score

            st.markdown(f"""
            <div class="final-score-card">
                <h1>คะแนนรวมของคุณ</h1>
                <div style="font-size: 48px; font-weight: bold;">{final_score} / {max_possible_score}</div>
                <p>ยอดเยี่ยมมาก! ฝึกฝนต่อไปนะ</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("เริ่มใหม่ (ไฟล์เดิม)", key="tab3_restart"):
                st.session_state.tab3_q_index = 0
                st.session_state.tab3_total_score = 0  # Reset Score

                # Clear Question States
                keys_to_clear = [
                    k for k in st.session_state.keys() if k.startswith("tab3_q_")]
                for k in keys_to_clear:
                    del st.session_state[k]

                if 'tab3_finished_shown' in st.session_state:
                    del st.session_state.tab3_finished_shown
                st.rerun()

    else:
        st.info("👆 กรุณาอัปโหลดไฟล์ CSV")
        with st.expander("ℹ️ โปรแกรมรองรับไฟล์ข้อมูลนามสกุล **.csv** เข้ารหัสแบบ **UTF-8** เท่านั้น โดยต้องมีการจัดรูปแบบดังนี้ - คลิกเพื่ออ่าน"):
            st.markdown("""
            **โครงสร้างคอลัมน์:**
            
            1.  `id`: ลำดับที่ของโจทย์
            2.  `full_text`: ข้อความเต็มทั้งย่อหน้า (ใช้สำหรับอ้างอิง)
            3.  `split_text`: ข้อความที่แยกเป็นประโยคย่อย **โดยใช้เครื่องหมาย `|` (ขีดตั้ง) คั่นระหว่างประโยค**
                    
            **ตัวอย่างไฟล์ CSV:**
                    
                    ```csv
                    id,full_text,split_text
                    1,"ย่อหน้าที่ถูกต้อง","ประโยคที่ 1|ประโยคที่ 2|ประโยคที่ 3|ประโยคที่ ..."
                    2,"ย่อหน้าที่ถูกต้อง","ประโยคที่ 1|ประโยคที่ 2|ประโยคที่ 3|ประโยคที่ ..."                     
            """)

st.warning(
    "⚠️ โปรแกรมนี้จัดทำขึ้นเพื่อประกอบการเรียนการสอนในรายวิชา 2201227 ภาษาไทยเพื่อวิชาชีพในยุคดิจิทัล ภาคปลาย ปีการศึกษา 2568")
