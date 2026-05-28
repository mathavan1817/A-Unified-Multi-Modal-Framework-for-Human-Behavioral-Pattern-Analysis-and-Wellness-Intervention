from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
import random
import pymysql.cursors
import speech_recognition as sr
import pyttsx3
import re

# Load ML dependencies
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from joblib import load

# -------------------- LOAD PRETRAINED MODEL --------------------
model = load_model("lstm_model.h5")
tokenizer = load("tokenizer.joblib")
label_encoder = load("label_encoder.joblib")

MAX_LEN = 100  # Change based on your training config

# -------------------- FLASK APP --------------------
app = Flask(__name__)

# -------------------- PREDICTION FUNCTION --------------------
def predict_sentiment(text):
    sequence = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequence, maxlen=MAX_LEN)

    prediction = model.predict(padded)
    predicted_label = np.argmax(prediction, axis=1)

    return label_encoder.inverse_transform(predicted_label)[0]

# -------------------- DATABASE FUNCTIONS --------------------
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
            sql = f"SELECT * FROM `registor` WHERE `fname` = '{client_name}'"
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
        database='therapy_session',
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


def insert_response(client_name, question, response, sentiment):
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='therapy_session',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    try:
        with connection.cursor() as cursor:
            sql = f"INSERT INTO `{client_name}` (question, response, emotion) VALUES (%s, %s, %s)"
            cursor.execute(sql, (question, response, sentiment))
        connection.commit()
    finally:
        connection.close()

# -------------------- QUESTIONS --------------------
questions = [
     "What emotions have you been experiencing lately?",
    "Can you describe a recent situation that made you feel overwhelmed?",
    "How would you rate your current level of stress on a scale of 1 to 10?",
    "What are some coping mechanisms you use when you're feeling anxious?",
    "Have you noticed any patterns in your mood swings?",
    "What triggers your depressive episodes?",
    "What activities make you feel most relaxed and at ease?",
    "Do you feel like you have a strong support system?",
    "Have you been sleeping well lately? How many hours per night do you typically sleep?",
    "Are you experiencing any physical symptoms alongside your mental health concerns?",
    "How do you typically react when you're feeling angry?",
    "What negative thought patterns have you noticed in yourself?",
    "Have you been setting realistic goals for yourself?",
    "What activities or hobbies do you find fulfilling?",
    "Do you feel like your self-esteem has been affected by your mental health struggles?",
    "What are some things you're grateful for right now?",
    "Are there any past traumas that still affect you today?",
    "How do you usually deal with conflicts in your relationships?",
    "What are your biggest fears and worries?",
    "Do you feel comfortable expressing your emotions to others?",
    "Have you experienced any changes in appetite or weight recently?",
    "How do you feel about the future?",
    "Do you find it difficult to make decisions?",
    "What role does exercise play in your life?",
    "Have you been engaging in any self-destructive behaviors?",
    "What do you think is the root cause of your anxiety?",
    "How do you define success, and do you feel like you're achieving it?",
    "Do you feel like you have a sense of purpose in life?",
    "What are some positive affirmations you can tell yourself?",
    "Have you ever sought therapy or counseling before? If so, what was your experience like?",
    "Do you feel like your mental health struggles impact your relationships?",
    "What do you do to relax and unwind?",
    "How do you feel about asking for help when you need it?",
    "Do you feel like you're in control of your life?",
    "What activities or situations tend to make you feel anxious?",
    "Do you have any unhealthy habits you'd like to change?",
    "How do you usually handle setbacks?",
    "Are you satisfied with your work-life balance?",
    "Do you feel like you're able to communicate effectively with others?",
    "What do you think is the biggest barrier to your happiness?",
    "How do you feel about taking medication for your mental health?",
    "What's something positive that happened to you today?",
    "Do you feel like you're able to express your true self to others?",
    "What role does spirituality or religion play in your life, if any?",
    "How do you react when you're feeling overwhelmed?",
    "What are some activities that help you feel grounded and present?",
    "Do you have any unresolved conflicts with friends or family?",
    "How do you feel about setting boundaries with others?",
    "What are your greatest strengths?",
    "Do you have a healthy support system?",
    "How do you feel about your body image?",
    "What steps can you take to improve your self-care routine?",
    "Do you feel like you're living up to your full potential?",
    "How do you feel about your career or academic path?",
    "What brings you the most joy in life?",
    "How do you feel about your current living situation?",
    "Do you have a history of substance abuse or addiction?",
    "What role do negative thoughts play in your daily life?",
    "How do you typically handle criticism?",
    "Are there any activities you used to enjoy but no longer find pleasure in?",
    "How do you feel about your financial situation?",
    "What are some things you can do to manage your stress more effectively?",
    "Do you feel like you have a good work-life balance?",
    "How do you feel about the state of your physical health?",
    "Are there any past experiences you haven't fully processed?",
    "What are some goals you have for your future?",
    "How do you feel about your level of productivity?",
    "What role does social media play in your life, and how does it affect your mental health?",
    "How do you typically handle feelings of loneliness?",
    "What are your biggest sources of motivation?",
    "How do you feel about your level of independence?",
    "Do you have a healthy outlet for expressing your emotions?",
    "What steps can you take to improve your relationships?",
    "How do you feel about your level of resilience?",
    "What are some things that make you feel proud of yourself?",
    "Are there any negative influences in your life that you need to remove?",
    "How do you typically deal with change?",
    "What are your biggest sources of stress?",
    "How do you feel about the current state of your mental health?",
    "What are your long-term goals?",
    "What are some things you can do to increase your self-confidence?",
    "How do you feel about your ability to handle challenges?",
    "What are your favorite ways to practice self-care?",
    "Do you feel like you're able to forgive yourself for past mistakes?",
    "How do you typically handle feelings of guilt or shame?",
    "What are some things you're looking forward to in the future?",
    "Do you feel like you're living in alignment with your values?",
    "How do you feel about your overall level of happiness?",
    "What do you think is the biggest obstacle to your personal growth?",
    "What are some things you can do to foster a more positive mindset?",
    "How do you typically handle feelings of sadness or grief?",
    "What are your thoughts on therapy or counseling?",
    "Do you feel like you're able to effectively manage your time?",
    "How do you typically handle conflicts with others?",
    "What are some ways you can practice gratitude in your daily life?",
    "How do you feel about your ability to communicate your needs to others?",
    "What are some small changes you can make to improve your daily life?",
    "Do you feel like you're able to assert yourself in social situations?",
    "How do you typically handle feelings of jealousy or envy?",
    "What are your biggest sources of support?",
    "How do you feel about your level of emotional intelligence?",
    "What are some things you can do to improve your problem-solving skills?",
    "Do you feel like you're able to live authentically?",
    "How do you typically handle feelings of insecurity?",
    "What are some things you can do to increase your sense of fulfillment?",
    "Do you feel like you're able to maintain healthy boundaries with others?",
    "How do you typically handle feelings of anger or frustration?",
    "What are your thoughts on mindfulness or meditation?",
    "How do you feel about your level of self-awareness?",
    "What are some things you can do to improve your communication skills?",
    "Do you feel like you're able to accept yourself as you are?",
    "How do you typically handle feelings of overwhelm?",
    "What are your thoughts on self-care and its importance?",
]

# -------------------- SPEECH --------------------
def recognize_speech(recognizer, microphone):
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio).lower()
    except:
        return "Recognition failed"


def ai_say(server, text):
    server.say(text)
    server.runAndWait()

# -------------------- ROUTES --------------------
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process_input', methods=['POST'])
def process_input():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    engine = pyttsx3.init()

    ai_say(engine, "Welcome to the therapy session")

    responses = []
    client_name = retrieve_most_recent_client_name()
    client_info = retrieve_all_information_from_database(client_name)

    for _ in range(4):
        question = random.choice(questions)
        ai_say(engine, question)

        while True:
            response = recognize_speech(recognizer, microphone)
            print("User:", response)

            if "Recognition failed" not in response:
                sentiment = predict_sentiment(response)
                responses.append(sentiment)

                insert_response(client_name, question, response, sentiment)
                break
            else:
                ai_say(engine, "Please repeat")

    # Final sentiment
    final_sentiment = max(set(responses), key=responses.count)

    if final_sentiment.lower() == 'sad':
        msg = "Things may feel tough, but this will pass."
    elif final_sentiment.lower() == 'happy':
        msg = "It's great to see your happiness!"
    elif final_sentiment.lower() == 'angry':
        msg = "Take a breath and try to channel your energy positively."
    else:
        msg = "You seem calm. Keep building on that balance."

    ai_say(engine, msg)

    if client_info:
        for info in client_info:
            store_additional_information(
                info['fname'],
                info['phoneno'],
                info['dob'],
                final_sentiment
            )

    ai_say(engine, "Thank you for your time")

    return jsonify({'responses': responses})


# -------------------- RUN --------------------
if __name__ == '__main__':
    app.run(port=5001)