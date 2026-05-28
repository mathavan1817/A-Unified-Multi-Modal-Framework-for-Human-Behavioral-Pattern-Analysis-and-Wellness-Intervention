# app.py

from flask import Flask, render_template, request
import threading
import cv2
import numpy as np
from keras.models import model_from_json
import speech_recognition as sr
import pyttsx3
import random
import time
import sys
from collections import Counter
import speech_recognition as sr
import random
import pyttsx3
import pymysql.cursors
import re
app = Flask(__name__, static_url_path='/static')


# Load the trained model
json_file = open("facialemotionmodel.json", "r")
model_json = json_file.read()
json_file.close()
model = model_from_json(model_json)
model.load_weights("facialemotionmodel.h5")

# Load the Haar cascade for face detection
haar_file = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(haar_file)

# Function to extract features from the image
def extract_features(image):
    feature = np.array(image)
    feature = feature.reshape(1, 48, 48, 1)
    return feature / 255.0

# Dictionary to map label indices to emotions
labels = {0: 'angry', 1: 'disgust', 2: 'fear', 3: 'happy', 4: 'neutral', 5: 'sad', 6: 'surprise'}

# Initialize counters for each emotion
emotion_counts = {label: 0 for label in labels.values()}

# Initialize speech recognition and synthesis objects
recognizer = sr.Recognizer()

# Initialize pyttsx3 engine
engine = None

# Lock to ensure safe access to the engine
engine_lock = threading.Lock()

# Function to initialize pyttsx3 engine
def initialize_engine():
    global engine
    with engine_lock:
        if engine is None:
            engine = pyttsx3.init()

# Function to speak out the given text
def speak(text):
    initialize_engine()
    with engine_lock:
        engine.say(text)
        engine.runAndWait()

def retrieve_all_information_from_database(client_name):
    connection = pymysql.connect(
        host='localhost',
        user='root',  # Change to your MySQL username
        password='',  # Change to your MySQL password
        database='registration',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    try:
        with connection.cursor() as cursor:
            # Query to retrieve all information based on first name
            sql = f"SELECT * FROM `registor` WHERE `fname` = '{client_name}'"
            cursor.execute(sql)
            return cursor.fetchall()  # Retrieve all rows of data
    finally:
        connection.close()

def store_additional_information(name, mobile, dob, femotion):
    connection = pymysql.connect(
        host='localhost',
        user='root',  # Change to your MySQL username
        password='',  # Change to your MySQL password
        database='video_rec',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    try:
        with connection.cursor() as cursor:
            # Insert additional information into another table
            sql = "INSERT INTO finalemotion (name, mobile, dob, femotion) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (name, mobile, dob, femotion))
        connection.commit()
    finally:
        connection.close()
def retrieve_most_recent_client_name():
    connection = pymysql.connect(
        host='localhost',
        user='root',  # Change to your MySQL username
        password='',  # Change to your MySQL password
        database='registration',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    try:
        with connection.cursor() as cursor:
            # Query to retrieve the most recent client name
            sql = "SELECT fname FROM registor ORDER BY id DESC LIMIT 1"
            cursor.execute(sql)
            result = cursor.fetchone()  # Fetch the most recent client name
            if result:
                return result['fname']  # Return the client name
            else:
                return None  # Return None if no client name is found
    finally:
        connection.close()
# List of sample questions
questions = [
    "How are you feeling today?",
    "What's on your mind?",
    "Is there anything bothering you?",
    "What made you smile today?",
    "What's something you're grateful for?",
    "Tell me about your favorite memory.",
    "What's one thing you're looking forward to?"
]

# Function to ask questions via microphone
def ask_questions():
    # Ask questions via microphone and detect emotions
    question_counter = 0
    for question in questions:
        speak(question)
        time.sleep(4)  # Wait for 4 seconds before asking the next question
        simulated_emotion = random.choice(list(labels.values()))
        print("Simulated emotion based on user response:", simulated_emotion)
        # Increment the count for the simulated emotion
        emotion_counts[simulated_emotion] += 1
        question_counter += 1
        if question_counter > 2:
            break

    # Close the entire program
    sys.exit()

# Function to capture frames, display questions, and predict emotions
def capture_frames():
    # Start capturing frames from webcam
    webcam = cv2.VideoCapture(0)
    # Initialize timer variables
    start_time = time.time()
    elapsed_time = 0
    # Initialize question index
    question_index = 0
    question_timer_started = False
    while elapsed_time < 15:  # Capture frames for 15 seconds
        ret, frame = webcam.read()
        if not ret:
            break
        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Detect faces in the frame
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        try:
            for (x, y, w, h) in faces:
                # Extract face region
                face_img = gray[y:y + h, x:x + w]
                # Resize face image to match the model input size
                face_img = cv2.resize(face_img, (48, 48))
                # Extract features and make prediction
                img = extract_features(face_img)
                pred = model.predict(img)
                # Get predicted emotion label
                prediction_label = labels[pred.argmax()]
                # Increment the count for the predicted emotion
                emotion_counts[prediction_label] += 1
                # Display emotion label on the frame
                cv2.putText(frame, prediction_label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            # Start asking questions after 4 seconds
            if not question_timer_started:
                question_timer_started = True
                start_question_time = time.time()
            question_elapsed_time = time.time() - start_question_time
            if question_elapsed_time >= 4:
                # Display the question on the frame
                question = questions[question_index]
                cv2.putText(frame, question, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                question_index = (question_index + 1) % len(questions)
            # Display the frame
            cv2.imshow("Webcam Feed", frame)
            # Calculate elapsed time
            current_time = time.time()
            elapsed_time = current_time - start_time
            # Check for key press to move to the next question
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        except cv2.error:
            pass
    client_name = retrieve_most_recent_client_name()
    client_info = retrieve_all_information_from_database(client_name)
    # Release the webcam and close all windows
    webcam.release()
    cv2.destroyAllWindows()
    # Determine the final output based on the maximum occurrence of each emotion
    final_output = max(emotion_counts, key=emotion_counts.get)
    # Speak out the final emotion detected
    engine.say("Based on our conversation, I sense that you are feeling " + final_output)
    print("Final Emotion Prediction:", final_output)
    if client_info:
            for info in client_info:
                store_additional_information(info['fname'], info['phoneno'], info['dob'], final_output)
 
@app.route('/start_program')
def index():
    return render_template('index.html')

@app.route('/end_program', methods=['POST'])
def end_program():
    # Close the camera feed
    sys.exit()

@app.route('/')
def start_program():
    capture_thread = threading.Thread(target=capture_frames)
    questions_thread = threading.Thread(target=ask_questions)
    capture_thread.start()
    questions_thread.start()
    return render_template('index.html')  # Render the HTML template


if __name__ == '__main__':
    app.run(port=5002)
