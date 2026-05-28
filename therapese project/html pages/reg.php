<?php
$servername = "localhost";
$username = "root"; // Change to your MySQL username
$password = ""; // Change to your MySQL password
$database = "registration";

// Create connection
$conn = new mysqli($servername, $username, $password, $database);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $firstname = $_POST['fname'];
    $lname = $_POST['lname'];
    $Email = $_POST['email'];
    $cnum = $_POST['phoneno'];
    $date = $_POST['date'];
    $gender = $_POST['gender'];
    $uname = $_POST['uname'];
    $password = $_POST['pass'];

    if (!empty($Email) && !empty($password) && !is_numeric($Email)) {
        // Retrieve the current maximum primary key value
        $sql_max_id = "SELECT MAX(id) AS max_id FROM registor";
        $result_max_id = $conn->query($sql_max_id);
   
        if ($result_max_id->num_rows > 0) {
            $row_max_id = $result_max_id->fetch_assoc();
            $max_id = $row_max_id["max_id"];

            // Generate a new primary key value
            $new_id = $max_id + 1;

            $query = "INSERT INTO registor (fname, lname, email, phoneno, dob, gender, uname, pass, id) 
                      VALUES ('$firstname', '$lname', '$Email', '$cnum', '$date', '$gender', '$uname', '$password', '$new_id')";
            if ($conn->query($query) === TRUE) {
                
                header("location: index.php");
            } else {
                echo "<script type='text/javascript'> alert('Error: " . $conn->error . "')</script>";
            }
        } else {
            echo "<script type='text/javascript'> alert('Error: Unable to retrieve maximum id')</script>";
        }
    } else {
        echo "<script type='text/javascript'> alert('Please enter valid information')</script>";
    }
}

// Close connection
$conn->close();
?>

<?php

// Function to create a new table for each client
function create_client_table($client_name) {
    // Remove special characters from client name to prevent SQL syntax errors
    $client_name = preg_replace('/\W+/', '', $client_name);

    $servername = "localhost"; // Change to your MySQL server name
    $username = "root"; // Change to your MySQL username
    $password = ""; // Change to your MySQL password
    $database = "therapy_session"; // Change to your MySQL database name

    // Create connection
    $conn = new mysqli($servername, $username, $password, $database);

    // Check connection
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }

    try {
        // Define the SQL query to create a new table for the client
        $sql = "CREATE TABLE IF NOT EXISTS `$client_name` (
            id INT AUTO_INCREMENT PRIMARY KEY,
            question TEXT,
            response TEXT,
            emotion TEXT
        )";

        // Execute the SQL query
        if ($conn->query($sql) === TRUE) {
            echo "Table created successfully for client $client_name";
        } else {
            echo "Error creating table for client $client_name: " . $conn->error;
        }
    } finally {
        // Close connection
        $conn->close();
    }
}

// Example usage:
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $firstname = $_POST['fname']; // Assuming you're receiving the client's first name via POST
    create_client_table($firstname);
}

?>
<?php

// Function to create a new table for each client
function create_client_table_chat($client_name) {
    // Remove special characters from client name to prevent SQL syntax errors
    $client_name = preg_replace('/\W+/', '', $client_name);

    $servername = "localhost"; // Change to your MySQL server name
    $username = "root"; // Change to your MySQL username
    $password = ""; // Change to your MySQL password
    $database = "text_recognition"; // Change to your MySQL database name

    // Create connection
    $conn = new mysqli($servername, $username, $password, $database);

    // Check connection
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }

    try {
        // Define the SQL query to create a new table for the client
        $sql = "CREATE TABLE IF NOT EXISTS `$client_name` (
            id INT AUTO_INCREMENT PRIMARY KEY,
            question TEXT,
            response TEXT,
            emotion TEXT
        )";

        // Execute the SQL query
        if ($conn->query($sql) === TRUE) {
            echo "Table created successfully for client $client_name";
        } else {
            echo "Error creating table for client $client_name: " . $conn->error;
        }
    } finally {
        // Close connection
        $conn->close();
    }
}

// Example usage:
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $firstname = $_POST['fname']; // Assuming you're receiving the client's first name via POST
    create_client_table_chat($firstname);
}

?>



<html lang="en" dir="ltr">
<head>
      <meta charset="utf-8">
      <title>REGISTRATION FORM</title>
      <link rel="stylesheet" href="login.css">
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css"/>
   </head>
   <body>
      <div class="container">
        <h3><img src="TRUE LOGO.png" width="15px" height="15px;">&nbsp;&nbsp;THERAPEASE</h3>
         <header>REGISTRATION FORM</header>
         <div class="progress-bar">
            <div class="step">
               <p>
                  Name
               </p>
               <div class="bullet">
                  <span>1</span>
               </div>
               <div class="check fas fa-check"></div>
            </div>
            <div class="step">
               <p>
                  Contact
               </p>
               <div class="bullet">
                  <span>2</span>
               </div>
               <div class="check fas fa-check"></div>
            </div>
            <div class="step">
               <p>
                  Birth
               </p>
               <div class="bullet">
                  <span>3</span>
               </div>
               <div class="check fas fa-check"></div>
            </div>
            <div class="step">
               <p>
                  Submit
               </p>
               <div class="bullet">
                  <span>4</span>
               </div>
               <div class="check fas fa-check"></div>
            </div>
         </div>
         <div class="form-outer">
            <form action="" method="POST">
               <div class="page slide-page">
                  <div class="title">
                     Basic Info :
                  </div>
                  <div class="field">
                     <div class="label">
                        First Name
                     </div>
                     <input type="text" name="fname" required>
                  </div>
                  <div class="field">
                     <div class="label">
                        Last Name
                     </div>
                     <input type="text" name="lname" required>
                  </div>
                  <div class="field">
                     <button class="firstNext next">Next</button>
                  </div>
               </div>
               <div class="page">
                  <div class="title">
                     Contact Info :
                  </div>
                  <div class="field">
                     <div class="label">
                        Email Address
                     </div>
                     <input type="text"  name="email">
                  </div>
                  <div class="field">
                     <div class="label">
                        Phone Number
                     </div>
                     <input type="Number" name="phoneno">
                  </div>
                  <div class="field btns">
                     <button class="prev-1 prev">Previous</button>
                     <button class="next-1 next">Next</button>
                  </div>
               </div>
               <div class="page">
                  <div class="title">
                     Date of Birth :
                  </div>
                  <div class="field">
                     <div class="label">
                        Date
                     </div>
                     <input type="date" name="date">
                  </div>
                  <div class="field">
                     <div class="label">
                        Gender
                     </div>
                     <input type="text" name="gender">
                  </div>
                  <div class="field btns">
                     <button class="prev-2 prev">Previous</button>
                     <button class="next-2 next">Next</button>
                  </div>
               </div>
               <div class="page">
                  <div class="title">
                     Login Details :
                  </div>
                  <div class="field">
                     <div class="label">
                        Username
                     </div>
                     <input type="text" name="uname">
                  </div>
                  <div class="field">
                     <div class="label">
                        Password
                     </div>
                     <input type="password" name="pass">
                  </div>
                  <div class="field btns">
                     <button class="prev-3 prev">Previous</button>
                     <button class="submit" value="Submit" onclick="index.php">Submit</button>
                  </div>
               </div>
            </form>
         </div>
      </div>
      <script src="login.js"></script>
   </body>
</html>