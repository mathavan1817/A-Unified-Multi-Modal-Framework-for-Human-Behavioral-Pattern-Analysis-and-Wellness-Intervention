<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Medical Report</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background-color: #f5f5f5;
        }

        .container {
            width: 80%;
            max-width: 800px;
            padding: 20px;
            background-color: #fff;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }

        h1, h2 {
            color: #333;
            border-bottom: 2px solid #333;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }

        h2 {
            font-size: 1.5em;
            margin-top: 30px;
        }

        p {
            margin-bottom: 10px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }

        th, td {
            padding: 8px;
            text-align: left;
            border: 1px solid #ddd;
        }

        th {
            background-color: #f2f2f2;
        }

        button {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            cursor: pointer;
            border-radius: 5px;
            font-size: 16px;
        }

        button:hover {
            background-color: #45a049;
        }
    </style>
</head>
<body>
    <div class="container">
        

        <!-- Patient Details -->
        <h2 style="text-align: center; padding-top:1150px;">Medical Report</h2>
        <h2 style="">Patient Details</h2>
        


        <div class="patient-details">
            <strong style="display: inline-block;">Name  :  </strong><span style="display: inline-block;">
            <?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "registration";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT fname FROM registor ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);
                

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["fname"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></span>
                <br>
            <strong style="display: inline-block;">Date Of Birth  :  </strong><span style="display: inline-block;">
            <?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "registration";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT dob FROM registor ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["dob"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></span>
                <br>
                <strong style="display: inline-block;">Mobile NO  :  </strong><span style="display: inline-block;">
            <?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "registration";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT phoneno FROM registor ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["phoneno"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></span>
                <br>
            <strong style="display: inline-block;">Gender  :  </strong><span style="display: inline-block;">
            <?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "registration";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT gender FROM registor ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["gender"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></span>
        </div>
        <h2>Text Session</h2>
        <table>
            <tr>
                <th>Date</th>
                <th>Final Emotion</th>
            </tr>
            <tr>
                <td><?php
                echo date("Y-m-d");

                ?></span></td>
                
                <td><?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "text_recognition";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);
                    
                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["femotion"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></td>
            </tr>
            
            
        </table>
        <!-- Video Session -->
        <h2>Audio Session</h2>
        <table>
            <tr>
                <th>Date</th>
                <th>Final Emotion</th>
            </tr>
            <tr>
                <td><?php
                echo date("Y-m-d");

                ?></span></td>
                
                <td><?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "therapy_session";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["femotion"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></td>
            </tr>
            
            
        </table>
        
        <h2>video Session</h2>
        <table>
            <tr>
                <th>Date</th>
                <th>Final Emotion</th>
            </tr>
            <tr>
                <td><?php
                echo date("Y-m-d");

                ?></span></td>
                
                <td><?php
                $servername = "localhost";
                $username = "root";
                $password = "";
                $database = "video_rec";
                // Create connection
                $conn = new mysqli($servername, $username, $password, $database);
                // Check connection
                if ($conn->connect_error) {
                    die("Connection failed: " . $conn->connect_error);
                }
                // Prepare SQL statement to retrieve data from the database
                $sql = "SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1";
                $result = $conn->query($sql);

                if ($result->num_rows > 0) {
                    // Output data of the most recent registration
                    while($row = $result->fetch_assoc()) {
                        echo "<p>". $row["femotion"] . "</p>";
                    }
                } else {
                    echo "0 results";
                }

                // Close connection
                $conn->close();
                ?></td>
            </tr>
            
            
        </table>
        <?php
            // Establish database connections
            $pdo1 = new PDO('mysql:host=localhost;dbname=text_recognition', 'root', '');
            $pdo2 = new PDO('mysql:host=localhost;dbname=therapy_session', 'root', '');
            $pdo3 = new PDO('mysql:host=localhost;dbname=video_rec', 'root', '');

            // Retrieve data from database 1
            $stmt1 = $pdo1->query("SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1");
            $data1 = $stmt1->fetchAll(PDO::FETCH_COLUMN);

            // Retrieve data from database 2
            $stmt2 = $pdo2->query("SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1");            
            $data2 = $stmt2->fetchAll(PDO::FETCH_COLUMN);

            // Retrieve data from database 3
            $stmt3 = $pdo3->query("SELECT femotion FROM finalemotion ORDER BY id DESC LIMIT 1");            
            $data3 = $stmt3->fetchAll(PDO::FETCH_COLUMN);

            // Combine all data into one array
            $allData = array_merge($data1, $data2, $data3);

            // Count occurrences of each unique value
            $valueCounts = array_count_values($allData);

            // Find the maximum occurrence
            $maxValue = max($valueCounts);

            // Get the value(s) with maximum occurrence
            $maxValueData = array_keys($valueCounts, $maxValue);

            // Generate HTML report
            echo "<html><head><title>Maximum Occurrence Report</title></head><body>";
            
            
            echo "<ul>";
            foreach ($maxValueData as $value) {
                 "<li>$value</li>";
            echo "</ul>";
            }
            
            if($value=='Happy')
            {
                echo "<h2>Routine:</h2>";
                echo "<ul>";
                $activities = array(
                    "Sunrise Smile" => "Begin with a smile; it sets a positive tone for the day.",
                    "Nature Engagement" => "Spend time outdoors in natural sunlight or a green space.",
                    "Laugh Heartily" => "Watch or read something humorous to spark laughter.",
                    "Gracious Acts" => "Perform a small act of kindness or gratitude each day.",
                    "Creative Flow" => "Engage in a creative endeavor without judgment, just for fun.",
                    "Social Harmony" => "Share a positive moment or compliment with someone.",
                    "Starry Reflections" => "Before sleep, recall the happiest moment of your day."
                );

                // Loop through the array and print each activity and its description
                foreach ($activities as $activity => $description) {
                    echo "<h3><strong>->      $activity:</strong></h3> $description<br><br>";
                }
            }
            elseif($value=='Sad')
            
            {
                echo "<h2>Routine:</h2>";
                echo "<ul>";
                $activities = array(
                    "Sunlight Salutation" => "Greet the morning with a few minutes in natural light to boost your mood.",
                    "Savor a Moment" => "Enjoy a favorite morning beverage slowly, savoring each sip.",
                    "Quick Laugh" => "Watch a funny video or read a comic strip to spark a bit of joy.",
                    "Power Song" => "Listen to an uplifting or favorite song to energize your spirit.",
                    "Helping Hand" => "Do something small but helpful for someone else, even if it's just sending a kind message.",
                    "Gratitude Gesture" => "Write down one thing that made you smile or feel grateful today.",
                    "Reflection Ritual" => "Before bed, think of one step you'll take tomorrow to bring a little more happiness into your life."
                );

                // Loop through the array and print each activity and its description
                foreach ($activities as $activity => $description) {
                    echo "<h3><strong>->      $activity:</strong></h3> $description<br><br>";
                }
            }
            elseif($value=='Angry')
            {
                echo "<h2>Routine:</h2>";
                echo "<ul>";
                $activities = array(
                    "Breathe Deeply" => "Take slow, deep breaths to regain composure and calmness.",
                    "Move Your Body" => "Engage in physical activity to release built-up tension and stress.",
                    "Write it Down" => "Journal about your feelings to gain clarity and understanding of what's causing your anger.",
                    "Share with Someone" => "Confide in a trusted friend or family member to express your emotions and seek support.",
                    "Nature's Therapy" => "Spend time outdoors to connect with nature's soothing influence and gain perspective.",
                    "Mindful Moments" => "Practice mindfulness or meditation to cultivate inner peace and emotional resilience.",
                    "Reflect and Grow" => "Take time to reflect on the situation, learn from it, and consider how you can respond differently in the future for personal development."
                );

                // Loop through the array and print each activity and its description
                foreach ($activities as $activity => $description) {
                    echo "<h3><strong>->      $activity:</strong></h3> $description<br><br>";
                }
            }
            else{ 
                echo "<h2>Routine:</h2>";
                echo "<ul>";
                $activities = array(
                    "Morning Mindfulness" => "Start with a brief meditation or mindful breathing exercise.",
                    "Healthy Nourishment" => "Eat nutritious meals with a balance of proteins, carbs, and veggies.",
                    "Structured Schedule" => "Plan your day with a flexible but structured approach to tasks and activities.",
                    "Engage Intellectually" => "Stimulate your mind with reading, learning, or problem-solving.",
                    "Movement Breaks" => "Incorporate short breaks for stretching or a quick walk to refresh the body and mind.",
                    "Social Connection" => "Connect with friends, family, or colleagues, even if just for a quick chat or message exchange.",
                    "Evening Relaxation" => "Wind down with a calming activity like reading, listening to music, or practicing relaxation techniques before bed."
                );

                // Loop through the array and print each activity and its description
                foreach ($activities as $activity => $description) {
                    echo "<h3><strong>->      $activity:</strong></h3> $description<br><br>";
                }

            }



            echo "</ul>";
            echo "</body></html>";
            ?>


        <!-- Audio Session -->
        
        
        <!-- Download Button -->
        <button onclick="downloadReport()">Download Report</button>
    </div>

    <script>
        function downloadReport() {
            // Logic to initiate download
            alert("Downloading report...");
            // Example: window.location.href = 'download.php'; // replace download.php with your backend script
        }
    </script>
</body>
</html>
