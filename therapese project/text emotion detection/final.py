from flask import Flask, render_template, request
import random
import pymysql.cursors
import numpy as np
import joblib
import os

# ✅ LSTM imports
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# =========================
# LOAD MODEL + TOKENIZER + LABEL ENCODER
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

lstm_model = load_model(os.path.join(BASE_DIR, "lstm_model.h5"))
tokenizer = joblib.load(os.path.join(BASE_DIR, "tokenizer.joblib"))
label_encoder = joblib.load(os.path.join(BASE_DIR, "label_encoder.joblib"))

max_len = 100  # same as training

# =========================
# SENTIMENT PREDICTION
# =========================
def predict_sentiment(text):
    sequence = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequence, maxlen=max_len)

    prediction = lstm_model.predict(padded)
    predicted_class = np.argmax(prediction, axis=1)[0]

    # ✅ convert back to original label
    return label_encoder.inverse_transform([predicted_class])[0]


# =========================
# FLASK APP
# =========================
app = Flask(__name__)

# =========================
# DATABASE FUNCTIONS
# =========================
def retrieve_all_information_from_database(client_name):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='registration',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    try:
        with connection.cursor() as cursor:
            sql = f"SELECT * FROM registor WHERE fname = '{client_name}'"
            cursor.execute(sql)
            return cursor.fetchall()
    finally:
        connection.close()


def retrieve_most_recent_client_name():
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='registration',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    try:
        with connection.cursor() as cursor:
            sql = "SELECT fname FROM registor ORDER BY id DESC LIMIT 1"
            cursor.execute(sql)
            result = cursor.fetchone()
            return result['fname'] if result else None
    finally:
        connection.close()


def store_additional_information(name, mobile, dob, femotion):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='text_recognition',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    try:
        with connection.cursor() as cursor:
            sql = "INSERT INTO finalemotion (name, mobile, dob, femotion) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (name, mobile, dob, femotion))
        connection.commit()
    finally:
        connection.close()


def insert_response(client_name, question, response, predicted_emotion):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='text_recognition',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(f"SELECT MAX(id) FROM {client_name}")
            result = cursor.fetchone()
            max_id = result["MAX(id)"]

            new_id = max_id + 1 if max_id else 1

            sql = f"INSERT INTO {client_name} (id, question, response, emotion) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (new_id, question, response, predicted_emotion))
            connection.commit()
    finally:
        connection.close()


# =========================
# CHAT LOGIC
# =========================
user_responses = []

@app.route("/")
def index():
    return render_template("demo.html")


@app.route("/get", methods=["POST"])
def chat():
    global questions_asked, user_responses, client_name, client_info, client_age

    if "questions_asked" not in globals():
        questions_asked = 0
    if "user_responses" not in globals():
        user_responses = []

    msg = request.form["msg"]

    # Step 1: Name
    if questions_asked == 0:
        client_name = msg
        questions_asked += 1
        return f"Hi {client_name}, welcome to the therapy session. Please enter your age."

    # Step 2: Age
    elif questions_asked == 1:
        client_age = int(msg)
        questions_asked += 1
        return "Thank you for providing your age. Type 'Ready' when you're ready to begin."

    # Step 3: Start
    elif msg.lower() == "ready":
        client_name = retrieve_most_recent_client_name()
        client_info = retrieve_all_information_from_database(client_name)
        return get_chat_response()

    # Step 4: Questions
    elif questions_asked > 1:
        if questions_asked <= 9:
            sentiment = predict_sentiment(msg)
            user_responses.append(sentiment)

            insert_response(client_name, random_questions[questions_asked - 2], msg, sentiment)

            if questions_asked == 9:
                final_sentiment = max(set(user_responses), key=user_responses.count)

                if client_info:
                    for info in client_info:
                        store_additional_information(
                            info['fname'],
                            info['phoneno'],
                            info['dob'],
                            final_sentiment
                        )
                return "That's all for now. Thank you!"

            questions_asked += 1
            return get_chat_response()

        else:
            return "That's all for now. Thank you!"


# =========================
# QUESTIONS BASED ON AGE
# =========================
def get_chat_response():
    global questions_asked, random_questions

    if questions_asked < 9:
        if 15 <= client_age <= 30:
            questions_to_ask = [
    "How would you describe your current state of mental well-being?",
    "Can you share a recent situation where you felt proud of yourself?",
    "What are your main sources of stress in your life right now?",
    "How do you typically cope with difficult emotions like sadness or anxiety?",
    "Are there any goals or aspirations you're currently working towards?",
    "What activities or hobbies bring you joy and fulfillment?",
    "How would you rate the quality of your relationships with family and friends?",
    "Do you feel comfortable discussing your feelings and emotions with others?",
    "Are there any unresolved issues from your past that still affect you today?",
    "How do you envision your future, both personally and professionally?",
    "What role does self-care play in your daily routine?",
    "How do you handle setbacks or failures in your life?",
    "Do you feel a sense of belonging or community in your social circles?",
    "Are there any negative thought patterns or beliefs you'd like to challenge?",
    "What steps do you take to maintain a healthy work-life balance?",
    "How do you feel about your level of self-confidence and self-esteem?",
    "Do you have any fears or worries about the future?",
    "How do you prioritize your mental and emotional well-being?",
    "What support systems do you have in place during challenging times?",
    "Are there any changes you'd like to make in your life to improve your overall happiness?",
    "How do you manage your time and responsibilities effectively?",
    "What motivates you to keep moving forward in life?",
    "Do you feel a sense of purpose or direction in your life?",
    "How do you navigate conflicts or disagreements with others?",
    "What strategies do you use to stay resilient during tough times?",
    "Are there any habits or behaviors you'd like to change or improve?",
    "How do you define success and fulfillment in your life?",
    "What are some positive aspects of yourself that you're proud of?",
    "Do you feel supported in pursuing your goals and dreams?",
    "How do you handle peer pressure or societal expectations?",
    "What role does gratitude play in your daily life?",
    "Are there any areas of personal growth or development you're currently focusing on?",
    "How do you balance the demands of school, work, and personal life?",
    "What motivates you to take care of your physical health and well-being?",
    "Do you have a strong sense of identity and self-awareness?",
    "How do you handle periods of uncertainty or change?",
    "Are there any patterns in your behavior or emotions that you'd like to explore further?",
    "What are your main sources of inspiration and creativity?",
    "How do you deal with feelings of loneliness or isolation?",
    "Do you feel optimistic about the future, despite challenges?",
    "What role do friendships and social connections play in your life?",
    "How do you express your emotions and feelings in healthy ways?",
    "Are there any past experiences that have shaped who you are today?",
    "What do you enjoy most about being in the age group of 15 to 30?",
    "How do you handle peer pressure or influence from others?",
    "What are your thoughts on the importance of mental health awareness?",
    "How do you manage stress and pressure in your daily life?",
    "Are there any areas of your life where you'd like to see improvement or growth?",
    "How do you maintain a positive mindset during challenging times?",
    "What advice would you give to your younger self?",
    "How do you stay connected with your emotions and feelings?",
    "Do you feel like you're living in alignment with your values and beliefs?",
    "What role do hobbies and interests play in your overall happiness?",
    "How do you foster meaningful connections and relationships with others?",
    "Are there any unresolved conflicts or issues in your life that you'd like to address?",
    "What steps do you take to manage your mental and emotional well-being?",
    "How do you define success and fulfillment on your own terms?",
    "What are your hopes and aspirations for the future?",
    "How do you handle criticism or feedback from others?",
    "Do you feel comfortable seeking support or help when you need it?",
    "What are your main priorities and goals in life right now?",
    "How do you practice self-care and self-compassion in your daily life?",
    "Are there any areas of your life where you'd like to see more balance?",
    "What brings you the most joy and satisfaction in life?",
    "How do you handle challenges or obstacles that come your way?",
    "Do you feel like you're growing and evolving as a person?",
    "What are your thoughts on the role of technology and social media in your life?",
    "How do you stay grounded and centered amidst the busyness of life?",
    "Are there any dreams or aspirations you're currently pursuing?",
    "How do you stay connected with your values and beliefs?",
    "What do you appreciate most about yourself?",
    "How do you navigate peer pressure and societal expectations?",
    "Are there any habits or behaviors you'd like to cultivate or change?",
    "What do you find most fulfilling about your relationships with others?",
    "How do you stay motivated and focused on your goals?",
    "Do you feel a sense of purpose or direction in your life?",
    "What are your main sources of stress and pressure?",
    "How do you manage your time and priorities effectively?",
    "What role do creativity and self-expression play in your life?",
    "How do you handle setbacks and disappointments?",
    "Do you feel confident in your ability to overcome challenges?",
    "What are your main sources of support and encouragement?",
    "How do you stay resilient during difficult times?",
    "Are there any negative thought patterns or beliefs you'd like to challenge?",
    "How do you nurture and maintain your mental well-being?",
    "What steps do you take to foster a positive mindset?",
    "Do you feel fulfilled and satisfied with your life overall?",
    "What are your hopes and aspirations for the future?",
    "How do you stay connected with your emotions and feelings?",
    "Are there any areas of your life where you'd like to see more growth or improvement?",
    "How do you handle stress and pressure in your daily life?",
    "What role do relationships and social connections play in your well-being?",
    "How do you prioritize self-care and self-compassion?",
    "What brings you the most joy and fulfillment in life?",
    "How do you navigate transitions and changes in your life?",
    "Do you feel a sense of belonging and purpose in your community?",
    "What are your main sources of motivation and inspiration?",
    "How do you maintain a healthy work-life balance?",
    "Are there any dreams or goals you're currently pursuing?",
    "How do you overcome obstacles and challenges?",
    "Do you feel confident in your ability to achieve your goals?",
    "What steps do you take to build and maintain healthy relationships?",
    "How do you stay true to yourself and your values?",
    "What are your main priorities and values in life?",
    "How do you manage uncertainty and ambiguity?",
    "What role do hobbies and interests play in your life?",
    "How do you handle criticism and feedback?",
    "Do you feel comfortable asking for help and support when you need it?",
    "What brings you a sense of fulfillment and purpose?",
    "How do you stay grounded and centered amidst the ups and downs of life?",
    "Are there any areas of your life where you'd like to see more balance?",
    "What are your thoughts on the importance of mental health and well-being?",
    "How do you cope with stress and pressure?",
    "What role do gratitude and appreciation play in your life?",
    "How do you maintain a positive outlook on life?",
    "Do you feel connected to a sense of meaning and purpose?",
    "What are your main sources of resilience and strength?",
    "How do you handle difficult emotions and situations?",
    "What steps do you take to take care of your mental health?",
    "Do you feel like you're living authentically and in alignment with your values?",
    "What brings you a sense of joy and fulfillment?",
    "How do you navigate challenges and setbacks?",
    "Do you feel confident in your ability to overcome obstacles?",
    "What are your main sources of support and encouragement?",
    "How do you nurture your mental and emotional well-being?",
    "What strategies do you use to maintain a positive mindset?",
    "Do you feel satisfied with the direction your life is heading?",
    "What are your hopes and dreams for the future?",
    "How do you stay connected with your emotions and feelings?",
    "Are there any areas of your life where you'd like to see more growth?",
    "How do you handle stress and pressure in your daily life?",
    "What role do relationships and social connections play in your well-being?",
    "How do you prioritize self-care and self-compassion?",
    "What brings you the most joy and fulfillment?",
    "How do you navigate transitions and changes in your life?",
    "Do you feel a sense of belonging and purpose in your community?",
    "What are your main sources of motivation and inspiration?",
    "How do you maintain a healthy work-life balance?",
    "Are there any dreams or goals you're currently pursuing?",
    "How do you overcome obstacles and challenges?",
    "Do you feel confident in your ability to achieve your goals?",
    "What steps do you take to build and maintain healthy relationships?",
    "How do you stay true to yourself and your values?",
    "What are your main priorities and values in life?",
    "How do you manage uncertainty and ambiguity?",
    "What role do hobbies and interests play in your life?",
    "How do you handle criticism and feedback?",
    "Do you feel comfortable asking for help and support when you need it?",
    "What brings you a sense of fulfillment and purpose?",
    "How do you stay grounded and centered amidst the ups and downs of life?",
    "Are there any areas of your life where you'd like to see more balance?",
    "What are your thoughts on the importance of mental health and well-being?",
    "How do you cope with stress and pressure?",
    "What role do gratitude and appreciation play in your life?",
    "How do you maintain a positive outlook on life?",
    "Do you feel connected to a sense of meaning and purpose?",
    "What are your main sources of resilience and strength?",
    "How do you handle difficult emotions and situations?",
    "What steps do you take to take care of your mental health?",
    "Do you feel like you're living authentically and in alignment with your values?",
    "What brings you a sense of joy and fulfillment?",
    

]
        elif 31 <= client_age <= 50:
            questions_to_ask = [
    "How would you describe your current state of mental well-being?",
    "What are some of the biggest challenges you face in your daily life?",
    "How do you manage stress and pressure?",
    "Are there any unresolved issues from your past that still affect you today?",
    "What are your main sources of stress and anxiety?",
    "How do you typically cope with difficult emotions?",
    "What brings you a sense of fulfillment and purpose in life?",
    "Do you feel satisfied with your current career or professional path?",
    "How do you handle major life transitions or changes?",
    "What role do relationships and social connections play in your life?",
    "Do you feel supported by your friends and family?",
    "How do you prioritize your mental and emotional well-being?",
    "What steps do you take to maintain a healthy work-life balance?",
    "Are there any goals or aspirations you're currently working towards?",
    "How do you handle setbacks or failures?",
    "What motivates you to keep moving forward in life?",
    "Do you feel a sense of fulfillment in your personal relationships?",
    "How do you nurture and maintain your mental health?",
    "Are there any habits or behaviors you'd like to change or improve?",
    "How do you handle conflicts or disagreements with others?",
    "What are your main sources of joy and satisfaction?",
    "How do you deal with feelings of loneliness or isolation?",
    "Are there any dreams or goals you've yet to pursue?",
    "What brings you a sense of peace and tranquility?",
    "Do you feel optimistic about the future?",
    "How do you maintain a positive outlook on life?",
    "What role do hobbies and interests play in your overall happiness?",
    "How do you stay connected with your emotions and feelings?",
    "Are there any unresolved conflicts or issues in your life?",
    "How do you navigate midlife challenges and transitions?",
    "Do you feel a sense of purpose or direction in your life?",
    "What are your main priorities and values at this stage of life?",
    "How do you balance your personal and professional responsibilities?",
    "What steps do you take to manage your physical health and well-being?",
    "Are there any negative thought patterns or beliefs you'd like to challenge?",
    "How do you foster meaningful connections with others?",
    "Do you feel like you're living authentically and in alignment with your values?",
    "What are your thoughts on aging and mortality?",
    "How do you cope with the demands of daily life?",
    "What brings you a sense of fulfillment and contentment?",
    "How do you handle stressors related to finances or career?",
    "Are there any past experiences that have shaped who you are today?",
    "How do you find meaning and purpose in your life?",
    "What do you appreciate most about yourself?",
    "How do you stay resilient during tough times?",
    "Do you feel a sense of belonging and connection in your community?",
    "What steps do you take to maintain a healthy lifestyle?",
    "How do you manage feelings of regret or disappointment?",
    "Are there any areas of your life where you'd like to see growth or improvement?",
    "How do you foster a sense of gratitude and appreciation?",
]
        else:
            questions_to_ask =[
    "How do you perceive your overall life satisfaction at this stage?",
    "What are some of your greatest accomplishments in life?",
    "How do you handle feelings of loneliness or isolation?",
    "What brings you the most joy and fulfillment in your day-to-day life?",
    "Are there any unresolved issues from your past that still affect you today?",
    "How do you cope with the challenges of aging?",
    "What are your main sources of stress and anxiety?",
    "How do you stay connected with friends and family?",
    "What role do hobbies and interests play in your life?",
    "How do you maintain a sense of purpose and meaning?",
    "What are your thoughts on aging and mortality?",
    "How do you maintain your physical health and well-being?",
    "What brings you a sense of peace and tranquility?",
    "How do you navigate transitions and changes in your life?",
    "Do you feel satisfied with your current level of social support?",
    "How do you handle major life decisions and changes?",
    "What motivates you to keep moving forward in life?",
    "Are there any dreams or goals you've yet to pursue?",
    "How do you cope with feelings of loss or grief?",
    "What are your main priorities and values at this stage of life?",
    "How do you foster meaningful connections with others?",
    "Do you feel a sense of contentment and fulfillment?",
    "What brings you a sense of joy and satisfaction?",
    "How do you maintain a positive outlook on life?",
    "Are there any negative thought patterns or beliefs you'd like to challenge?",
    "How do you stay mentally sharp and engaged?",
    "What steps do you take to manage your emotional well-being?",
    "How do you handle conflicts or disagreements with others?",
    "How do you nurture and maintain your mental health?",
    "What role do spirituality or religion play in your life?",
    "How do you find meaning and purpose in your life?",
    "What do you appreciate most about yourself?",
    "How do you cope with the loss of loved ones?",
    "Are there any past experiences that have shaped who you are today?",
    "How do you maintain a healthy work-life balance?",
    "What steps do you take to stay active and engaged?",
    "How do you cope with feelings of regret or disappointment?",
    "Do you feel a sense of connection and belonging in your community?",
    "What are your thoughts on retirement and leisure?",
    "How do you manage stress related to finances or health?",
    "What brings you a sense of pride and accomplishment?",
    "How do you foster a sense of gratitude and appreciation?",
    "Are there any areas of your life where you'd like to see growth or improvement?",
    "How do you stay resilient during challenging times?",
    "Do you feel a sense of peace and acceptance?",
    "What steps do you take to stay socially connected?",
    "How do you navigate changes in your relationships?",
]


        random_questions = random.sample(questions_to_ask, 9)

        step = questions_asked - 1
        questions_asked += 1
        return random_questions[step]

    return "That's all for now. Thank you!"


# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)