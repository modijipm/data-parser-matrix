import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import io
import os

# --- CONFIGURE FILE PATHS ---
LOGO_PATH = "logo.png"
FOUNDER_PATH = "founder.png"

# --- HARDCODED SYSTEM DEFAULTS ---
INST_NAME = "Levelup Academy"
TEACHER_NAME = "Mr. Vaibhav Kukreja"
SUBJECT = "Maths"
WATERMARK = "Levelup Academy"

# --- CORE EMBEDDED SYSTEM POOL (COMPLETELY HARDCODED & CLEANED) ---
HARDCODED_CHAPTERS = {
    "Real Numbers": [
        {"Question": "A number N when divided by 16 gives the remainder 5. __________ is the remainder when the same number is divided by 8.", "Marks": 1},
        {"Question": "HCF of 3³ × 5⁴ and 3⁴ × 5² is ___________.", "Marks": 1},
        {"Question": "If a = xy² and b = x³y⁵ where x and y are prime numbers then LCM of (a, b) is _______.", "Marks": 1},
        {"Question": "In a factor tree, if a node y splits into 2 and x, and x splits into 5 and 7, find x and y.", "Marks": 1},
        {"Question": "If n is a natural number, then 25^(2n) - 9^(2n) is always divisible by :\n(a) 16   (b) 34   (c) both 16 or 34   (d) None of these", "Marks": 1},
        {"Question": "Given HCF (2520, 6600) = 120 and LCM (2520, 6600) = 252k, then value of 'k' is:\n(a) 165   (b) 550   (c) 990   (d) 1650", "Marks": 1},
        {"Question": "The product of HCF and LCM of the smallest prime number and the smallest composite number is:\n(a) 2   (b) 4   (c) 6   (d) 8", "Marks": 1},
        {"Question": "If the LCM of two numbers is 3600, then which of the following cannot be their HCF?\n(a) 600   (b) 500   (c) 400   (d) 150", "Marks": 1},
        {"Question": "The ratio of HCF and LCM of the least prime number and the least composite number is:\n(a) 1:2   (b) 2:1   (c) 1:3   (d) 1:1", "Marks": 1},
        {"Question": "The greatest number which divides both 30 and 80, leaving remainder 2 and 3 respectively is:\n(a) 10   (b) 7   (c) 14   (d) 11", "Marks": 1},
        {"Question": "All decimal numbers are:\n(a) rational numbers   (b) irrational numbers   (c) real numbers   (d) integers", "Marks": 1},
        {"Question": "Which of these numbers always end with the digits 6.\n(a) 4ⁿ   (b) 2ⁿ   (c) 6ⁿ   (d) 8ⁿ", "Marks": 1},
        {"Question": "Write the prime factor of 2 × 7 × 11 × 13 × 17 + 21", "Marks": 1},
        {"Question": "Write the form in which every odd integer can be written taking t as variable.", "Marks": 1},
        {"Question": "Find the least number which is divisible by all numbers from 1 to 10 (both inclusive).", "Marks": 1},
        {"Question": "The numbers 525 and 3000 are divisible by 3, 5, 15, 25 and 75. What is the HCF of 525 and 3000?", "Marks": 1},
        {"Question": "In a factor tree, if a node x splits into 2 and 210, 210 splits into 2 and 105, 105 splits into 3 and 35, and 35 splits into 5 and y, find the value of x : y.", "Marks": 1},
        {"Question": "Show that 12ⁿ cannot end with the digit 0 or 5 for any natural number n.", "Marks": 2},
        {"Question": "What is the smallest number by which √5 - √3 is to be multiplied to make it a rational number? Also find the number so obtained?", "Marks": 2},
        {"Question": "Find one rational number and one irrational number between √2 and √5.", "Marks": 2},
        {"Question": "If HCF of 144 and 180 is expressed in the form 13m - 3, find the value of m.", "Marks": 2},
        {"Question": "Find the value of : (-1)ⁿ + (-1)^(2n) + (-1)^(2n + 1) + (-1)^(4n + 2), where n is any positive odd integer.", "Marks": 2},
        {"Question": "Two tankers contain 850 litres and 680 litres of petrol respectively. Find the maximum capacity of a container which can measure the petrol of either tanker in exact number of times.", "Marks": 2},
        {"Question": "Express 2658 as a product of its prime factors.", "Marks": 3},
        {"Question": "If 7560 = 2³ × 3ᵖ × q × 7, find p and q.", "Marks": 3},
        {"Question": "Prove that √3 + √5 is irrational number.", "Marks": 3},
        {"Question": "Prove that 5 - (3/7)√3 is an irrational number.", "Marks": 3},
        {"Question": "Prove that 1/(2 - √5) is an irrational number.", "Marks": 3},
        {"Question": "Find HCF and LCM of 56 and 112 by prime factorization method.", "Marks": 3},
        {"Question": "Explain why:\n(i) 7 × 11 × 13 × 15 + 15 is a composite number\n(ii) 11 × 13 × 17 + 17 is a composite number.\n(iii) 1 × 2 × 3 × 5 × 7 + 3 × 7 is a composite number.", "Marks": 3},
        {"Question": "On a morning walk, three persons steps off together and their steps measure 40 cm, 42 cm, and 45 cm respectively. What is the minimum distance each should walk, so that each can cover the same distance in complete steps?", "Marks": 3},
        {"Question": "During a sale, colour pencils were being sold in the pack of 24 each and crayons in the pack of 32 each. If you want full packs of both and the same number of pencils and crayons, how many packets of each would you need to buy?", "Marks": 3},
        {"Question": "Find the largest number that divides 31 and 99 leaving remainder 5 and 8 respectively.", "Marks": 3},
        {"Question": "The HCF of 65 and 117 is expressible in the form 65m - 117. Find the value of m. Also find the LCM of 65 and 117 using prime factorization method.", "Marks": 3},
        {"Question": "Find HCF and LCM of 26, 65 and 117 using prime factorization.", "Marks": 3},
        {"Question": "Find the HCF of 180, 252 and 324.", "Marks": 3},
        {"Question": "Find the greatest number of six digits exactly divisible by 18, 24 and 36.", "Marks": 3},
        {"Question": "Three bells ring at intervals of 9, 12, 15 minutes respectively. If they start ringing together at a time, after how much time will they next ring together?", "Marks": 3},
        {"Question": "The length, breadth and height of a room are 8 m 25 cm, 6 m 75 cm and 4 m 50 cm respectively. Find the length of the longest rod that can measure the three dimensions of the room exactly.", "Marks": 3},
        {"Question": "Find HCF and LCM of 404 and 96 and verify that HCF × LCM = Product of two given number.", "Marks": 3},
        {"Question": "Find the HCF of 56, 96, 324 by prime factorization.", "Marks": 4},
        {"Question": "What will be the least possible number of the planks, if three pieces of timber 42 m, 49 m, and 63 m long have to be divided into planks of the same length?", "Marks": 4},
        {"Question": "Amit, Sunita and Sumit start preparing cards for all the persons in an old age home. In order to complete one card, they take 10, 16 and 20 minutes respectively. If they all started together, after what time will they begin preparing a new card together?", "Marks": 4},
        {"Question": "Aakriti decided to distribute milk in an orphanage on her birthday. The supplier brought two milk containers which contain 398 l and 436 l of milk. The milk is to be transferred to another containers so that 7 l and 11 l of milk is left in both the containers respectively. What will be the maximum capacity of the drum?", "Marks": 4},
        {"Question": "Find the smallest number, which when increased by 17, is exactly divisible by both 520 and 468.", "Marks": 4},
        {"Question": "A street shopkeeper prepares 396 Gulab jamuns and 342 ras-gullas. He packs them, in combination. Each container consists of either gulab jamuns or ras-gulla but have equal number of pieces. Find the number of pieces he should put in each box so that number of boxes are least. How many boxes will be packed in all?", "Marks": 4},
        {"Question": "Find the number nearest to 110000 but greater than 1 lakh, which is exactly divisible by 8, 15, 21.", "Marks": 4},
        {"Question": "In a seminar, the number of participants in Hindi, English and Mathematics are 60, 84 and 108 respectively. Find the minimum number of rooms required if in each room the same number of participants are to be seated and all of them being of the same subject.", "Marks": 4},
        {"Question": "State Fundamental Theorem of Arithmetic. Is it possible that HCF and LCM of two numbers be 24 and 540 respectively? Justify your answer.", "Marks": 4},
        {"Question": "Find the smallest number which when increased by 20 is exactly divisible by 90 and 144. Is LCM, a multiple of 144?", "Marks": 4},
        {"Question": "If the HCF of 1032 and 408 is expressible in the form 1032p - 408×5, find p.", "Marks": 4},
        {"Question": "The LCM of two numbers is 14 times their HCF. The sum of LCM and HCF is 600. If one of the number is 280. Find the other number.", "Marks": 4}
    ],
    "Polynomials": [
        {"Question": "If one zero of the polynomial P(x) = 5x² + 13x + k is reciprocal of the other, then value of k is:\n(a) 0   (b) 5   (c) 1/6   (d) 6", "Marks": 1},
        {"Question": "If α and β are the zeroes of the polynomial p(x) = x² - p(x + 1) - c such that (α + 1)(β + 1) = 0, then c = _________.", "Marks": 1},
        {"Question": "If one zero of the quadratic polynomial x² + 3x + k is 2, then the value of k is:\n(a) 10   (b) -10   (c) 5   (d) -5", "Marks": 1},
        {"Question": "If the zeroes of the quadratic polynomial x² + (a + 1)x + b are 2 and -3, then:\n(a) a = -7, b = -1\n(b) a = 5, b = -1\n(c) a = 2, b = -6\n(d) a = 0, b = -6", "Marks": 1},
        {"Question": "What should be added to the polynomial x² - 5x + 4, so that 3 is the zero of the resulting polynomial?\n(a) 1   (b) 2   (c) 4   (d) 5", "Marks": 1},
        {"Question": "If α and β are the zeroes of the polynomial f(x) = x² + x + 1, then 1/α + 1/β = ________.", "Marks": 1},
        {"Question": "The number of polynomials having zeroes -3 and 5 is:\n(a) Only one   (b) Infinite   (c) Exactly two   (d) at most two", "Marks": 1},
        {"Question": "If α and β are the zeroes of the polynomial x² - 1, then the value of (α + β) is:\n(a) 2   (b) 1   (c) -1   (d) 0", "Marks": 1},
        {"Question": "Which of the following is a quadratic polynomial having zeroes -2/3 and 2/3?\n(a) 4x² - 9   (b) 4/9(9x² + 4)   (c) x² + 9/4   (d) 5(9x² - 4)", "Marks": 1},
        {"Question": "The quadratic polynomial ax² + bx + c, a ≠ 0 is represented by a downward opening parabola graph (∩), then 'a' is:\n(a) Natural no.   (b) Whole no.   (c) Negative Integer   (d) Irrational no.", "Marks": 1},
        {"Question": "If 1 is one zero of the polynomial p(x) = ax² - 3(a - 1)x - 1, then find the value of 'a'.", "Marks": 1},
        {"Question": "Find the quadratic polynomial whose zeroes are (5 + 2√3) and (5 - 2√3).", "Marks": 1},
        {"Question": "If one zero of p(x) = 4x² - (8k² - 40k)x - 9 is negative of the other, then find the values of k.", "Marks": 1},
        {"Question": "What number should be subtracted to the polynomial x² - 5x + 4, so that 3 is a zero of polynomial so obtained?", "Marks": 1},
        {"Question": "How many (i) maximum, (ii) minimum number of zeroes can a quadratic polynomial have?", "Marks": 1},
        {"Question": "What will be the number of real zeroes of the polynomial x² + 1?", "Marks": 1},
        {"Question": "If α and β are zeroes of polynomial 6x² - 7x - 3, then form a quadratic polynomial whose zeroes are 2α and 2β.", "Marks": 1},
        {"Question": "If α and 1/α are zeroes of 4x² - 17x + k - 4, find the value of k.", "Marks": 1},
        {"Question": "What will be the number of zeroes of the polynomials whose graphs are parallel to (i) y-axis, (ii) x-axis?", "Marks": 1},
        {"Question": "What will be the number of zeroes of the polynomials whose graphs are either touching or intersecting the axis only at the points:\n(i) (-3, 0), (0, 2) & (3, 0)\n(ii) (0, 4), (0, 0) & (0, -4)", "Marks": 1},
        {"Question": "For what value of k, x² - 4x + k touches x-axis?", "Marks": 2},
        {"Question": "If the product of zeroes of ax² - 6x - 6 is 4, find the value of a. Hence find the sum of its zeroes.", "Marks": 2},
        {"Question": "If zeroes of x² - kx + 6 are in the ratio 3 : 2, find k.", "Marks": 2},
        {"Question": "If one zero of the quadratic polynomial (k² + k)x² + 68x + 6k is reciprocal of the other, find k.", "Marks": 2},
        {"Question": "If α and β are the zeroes of the polynomial x² - 5x + m such that α - β = 1, find m.", "Marks": 2},
        {"Question": "If the sum of squares of zeroes of the polynomial x² - 8x + k is 40, find the value of k.", "Marks": 2},
        {"Question": "If α and β are zeroes of the polynomial t² - t - 4, form a quadratic polynomial whose zeroes are 1/α and 1/β.", "Marks": 2},
        {"Question": "If α and β are zeroes of the polynomial 2x² + 7x + 5, then find (α - β).", "Marks": 2},
        {"Question": "If m and n are the zeroes of the polynomial 3x² + 11x - 4, find the value of (m/n) + (n/m).", "Marks": 2},
        {"Question": "Find a quadratic polynomial whose zeroes are (3 + √5)/5 and (3 - √5)/5.", "Marks": 2},
        {"Question": "Find the zeroes of the polynomial x² - 3x - m(m + 3).", "Marks": 3},
        {"Question": "Obtain zeroes of 4√3x² + 5x - 2√3 and verify relation between its zeroes and coefficients.", "Marks": 3},
        {"Question": "Form a quadratic polynomial, whose one zero is 8 and the product of zeroes is -56.", "Marks": 3},
        {"Question": "If -5 is one of the zeroes of 2x² + px - 15, and zeroes of p(x² + x) + k are equal to each other, find the value of k.", "Marks": 3},
        {"Question": "Find the value of k such that 3x² + 2kx + x - k - 5 has the sum of zeroes as half of their product.", "Marks": 3},
        {"Question": "If zeroes of the polynomial ax² + bx - c, a ≠ 0 are additive inverse of each other then what is the value of b?", "Marks": 3},
        {"Question": "If α and β are zeroes of x² - x - 2, find a polynomial whose zeroes are (2α + 1) and (2β + 1).", "Marks": 3},
        {"Question": "If α, β are zeroes of the quadratic polynomial 2x² + 5x + k, then find the value of 'k' such that (α + β)² - αβ = 24.", "Marks": 3},
        {"Question": "If one zero of the polynomial 2x² - 3x + p is 3, find the other zero and the value of 'p'.", "Marks": 3},
        {"Question": "Find a quadratic polynomial, whose zeroes are in the ratio 2 : 3 and their sum is 15.", "Marks": 3},
        {"Question": "If (x + a) is a factor of two quadratic polynomials x² + px + q and x² + mx + n, then prove that a = (n - q)/(m - p).", "Marks": 4},
        {"Question": "If one zero of the quadratic polynomial 4x² - 8kx + 8x - 9 is the negative of the other, then find the zeroes of kx² + 3kx + 2.", "Marks": 4},
        {"Question": "If α, β are zeroes of the quadratic polynomial x² - 5x - 3, then form a polynomial whose zeroes are (2α + 3β) and (3α + 2β).", "Marks": 4},
        {"Question": "If one zero of the polynomial (k + 1)x² - 5x + 5 is multiplicative inverse of the other, then find the zeroes of kx² - 3kx + 9.", "Marks": 4},
        {"Question": "If the product of the zeroes of the quadratic polynomial kx² + 11x + 42 is 7, then find the zeroes of the polynomial (k - 4)x² + (k + 1)x + 5.", "Marks": 4},
        {"Question": "If α and β are zeroes of the polynomial x² + 4x + 3, find the polynomial whose zeroes are 1 + β/α and 1 + α/β.", "Marks": 4},
        {"Question": "Form a quadratic polynomial one of whose zero is 2 + √5 and sum of the zeroes is 4.", "Marks": 4},
        {"Question": "Form a polynomial whose zeroes are the reciprocal of the zeroes of p(x) = ax² + bx + c, a ≠ 0.", "Marks": 4},
        {"Question": "If (x + 2) is a factor of x² + px + 2q and p + q = 4 then what are the values of p and q?", "Marks": 4},
        {"Question": "If sum of the zeroes of 5x² + (p + q + r)x + pqr is zero, then find p³ + q³ + r³.", "Marks": 4},
        {"Question": "If the zeroes of x² + px + q are double in value to the zeroes of 2x² - 5x - 3, find p and q.", "Marks": 4}
    ]
}

# --- TWO-PASS CANVAS FOR ACCURATE DYNAMIC PAGE COUNTING ---
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 10)
        self.setFillColorRGB(0.3, 0.3, 0.3)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawString(50, 40, page_text)
        self.restoreState()


# --- HELPER FUNCTION TO SANITIZE TEXT ---
def clean_for_paragraph(text):
    if not isinstance(text, str):
        text = str(text)
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace("/", "&#47;")
    text = text.replace("^", "&#94;")
    text = text.replace("\n", "<br/>")
    return text

# --- FUNCTION TO GENERATE THE EXAM PDF ---
def generate_pdf(inst_name, teacher_name, subject, time_limit, max_marks, watermark, selected_questions_df, batch_name):
    buffer = io.BytesIO()
    c = NumberedCanvas(buffer, pagesize=letter)
    width, height = letter 

    c.saveState()
    c.setFont("Helvetica-Bold", 55)
    c.setFillColorRGB(0.96, 0.96, 0.96) 
    c.translate(width / 2.0, height / 2.0)
    c.rotate(45)
    c.drawCentredString(0, 0, watermark)
    c.restoreState()

    if os.path.exists(LOGO_PATH):
        try:
            c.drawImage(LOGO_PATH, 50, height - 75, width=50, height=50, preserveAspectRatio=True, mask='auto')
            c.setFont("Helvetica-Bold", 18)
            c.drawString(115, height - 55, inst_name.upper())
        except:
            c.setFont("Helvetica-Bold", 18)
            c.drawCentredString(width / 2.0, height - 50, inst_name.upper())
    else:
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(width / 2.0, height - 50, inst_name.upper())
    
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, height - 95, f"Batch: {batch_name}")
    c.drawString(50, height - 115, "Name: _____________________________________  Date: _______________")
    
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 140, f"Subject: {subject}")
    c.drawRightString(width - 50, height - 140, f"Max Marks: {max_marks}")
    c.drawString(50, height - 155, f"Time Allowed: {time_limit} Mins")
    c.line(50, height - 165, width - 50, height - 165)

    styles = getSampleStyleSheet()
    question_style = ParagraphStyle(
        name='QuestionStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=16  
    )

    y_position = height - 195 
    available_width = 430  

    for idx, row in selected_questions_df.reset_index().iterrows():
        raw_q_text = f"Q{idx+1}. {row['Question']}"
        clean_q_text = clean_for_paragraph(raw_q_text)
        marks_text = f"[{int(row['Marks'])} M]"
        
        p = Paragraph(clean_q_text, question_style)
        _, required_height = p.wrap(available_width, height)
        
        if y_position - required_height < 80: 
            c.showPage()
            y_position = height - 80
            
            c.saveState()
            c.setFont("Helvetica-Bold", 55)
            c.setFillColorRGB(0.96, 0.96, 0.96) 
            c.translate(width / 2.0, height / 2.0)
            c.rotate(45)
            c.drawCentredString(0, 0, watermark)
            c.restoreState()

        p.drawOn(c, 50, y_position - required_height + 10)
        c.setFont("Helvetica", 11)
        c.drawRightString(width - 50, y_position - 1, marks_text)
        
        y_position -= (required_height + 25) 

    c.setFont("Helvetica-Oblique", 10)
    c.drawRightString(width - 50, 40, f"Prepared by: {teacher_name}")

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

# --- STREAMLIT WEB APP UI CONFIGURATION ---
st.set_page_config(page_title="Levelup Academy Dashboard", layout="wide", page_icon="🎓", initial_sidebar_state="expanded")

if "selected_questions" not in st.session_state:
    st.session_state.selected_questions = {}

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    div[data-testid="stToolbar"] {display: none !important;}
    div[data-testid="stDecoration"] {display: none !important;}
    [data-testid="stSidebarCollapseButton"] { display: none !important; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stApp {
        background-color: #0b0c10 !important;
        color: #ffffff !important;
    }
    section[data-testid="stSidebar"] {
        background-color: #12141c !important;
        border-right: 1px solid #1f2330 !important;
    }
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span, section[data-testid="stSidebar"] div {
        color: #ffffff !important;
    }
    .main-title {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        background: linear-gradient(45deg, #d32f2f, #fbc02d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900;
        margin-bottom: 2px;
    }
    .sub-title {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        color: #9cb3c9;
        font-size: 16px;
        margin-bottom: 25px;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #12141c !important;
        border: 1px solid #222633 !important;
        border-radius: 12px !important;
        padding: 18px !important;
    }
    button[data-baseweb="tab"] {
        background-color: #181b26 !important;
        color: #9cb3c9 !important;
        border: 1px solid #222633 !important;
        padding: 10px 20px !important;
        font-weight: bold !important;
    }
    button[aria-selected="true"] {
        background: linear-gradient(45deg, #d32f2f, #fbc02d) !important;
        color: #ffffff !important;
    }
    .stCheckbox {
        padding: 12px 16px;
        background-color: #181b26;
        border-radius: 8px;
        margin-bottom: 8px;
        border-left: 3px solid #d32f2f;
    }
    .stCheckbox:hover {
        background-color: #1f2333;
        border-left: 3px solid #fbc02d;
    }
    .stButton>button {
        background: linear-gradient(45deg, #d32f2f, #fbc02d) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    div[data-testid="stDownloadButton"] button {
        background: #ffffff !important;
        color: #0b0c10 !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    if os.path.exists(FOUNDER_PATH):
        st.image(FOUNDER_PATH, use_container_width=True)
    st.markdown("""
        <div style='text-align: center; margin-bottom: 15px;'>
            <h3 style='margin-bottom:2px; background: linear-gradient(45deg, #d32f2f, #fbc02d); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>Levelup Academy</h3>
            <p style='font-size:14px; color:#9cb3c9; font-style:italic; margin-top:0;'>Empowering Excellence in Education</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #222633;'>", unsafe_allow_html=True)
    st.markdown(f"👤 **Founder:** {TEACHER_NAME}")
    st.markdown(f"📐 **Department:** {SUBJECT}")

# --- MAIN BRAND HEADER ---
col_logo, col_title = st.columns([1, 5])
with col_logo:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, width=110)
with col_title:
    st.markdown('<h1 class="main-title">LEVELUP ACADEMY</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Automated Examination Generation Hub</p>', unsafe_allow_html=True)

# --- Step 1 ---
with st.container(border=True):
    st.markdown("<h4 style='margin-top:0; color:#ffffff; font-weight:600;'>⏱️ Step 1: Set Examination Parameters</h4>", unsafe_allow_html=True)
    time_limit = st.number_input("Enter Time Limit (minutes)", min_value=1, value=60)
    batch_selection = st.selectbox("Select Batch", ("10XMT TTS", "10XMT MWF"))

# --- Step 2 ---
all_available_chapters = list(HARDCODED_CHAPTERS.keys())

with st.container(border=True):
    st.markdown("<h4 style='margin-top:0; color:#ffffff; font-weight:600;'>📚 Step 2: Select Chapter Questions</h4>", unsafe_allow_html=True)
    tabs = st.tabs(all_available_chapters)
    
    # -- Dynamic Hardcoded Tab Router --
    for i, chapter_name in enumerate(all_available_chapters):
        with tabs[i]:
            for idx, item in enumerate(HARDCODED_CHAPTERS[chapter_name]):
                unique_key = f"hardcoded_{chapter_name}_{idx}"
                label = f"**[{item['Marks']} M]** — {item['Question']}"
                if st.checkbox(label, key=unique_key, value=(unique_key in st.session_state.selected_questions)):
                    st.session_state.selected_questions[unique_key] = {"Question": item['Question'], "Marks": item['Marks']}
                elif unique_key in st.session_state.selected_questions:
                    del st.session_state.selected_questions[unique_key]

# --- STEP 3 ---
if st.session_state.selected_questions:
    final_questions_df = pd.DataFrame(st.session_state.selected_questions).T
    total_calculated_marks = int(final_questions_df['Marks'].sum())
    
    with st.container(border=True):
        col1, col2 = st.columns([1, 1])
        with col1:
            st.metric(label="Calculated Maximum Marks", value=f"{total_calculated_marks} Marks")
            st.write(f"Total Selected Questions: {len(final_questions_df)}")
        with col2:
            if st.button("✨ Compile Question Paper Layout", use_container_width=True):
                st.session_state.pdf_buffer = generate_pdf(INST_NAME, TEACHER_NAME, SUBJECT, time_limit, total_calculated_marks, WATERMARK, final_questions_df, batch_selection)
                st.success("Test paper compiled successfully!")
        
        if 'pdf_buffer' in st.session_state and st.session_state.pdf_buffer is not None:
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Download Ready Test Paper PDF",
                data=st.session_state.pdf_buffer,
                file_name=f"Maths_Test_{total_calculated_marks}M.pdf",
                mime="application/pdf",
                use_container_width=True
            )
else:
    st.info("💡 To begin generation, select questions from the chapter tabs above.")