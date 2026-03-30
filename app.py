from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Registration Form</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(to right, #4facfe, #00f2fe);
                margin: 0;
                padding: 0;
            }

            .container {
                width: 400px;
                margin: 50px auto;
                background: #fff;
                padding: 25px;
                border-radius: 10px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            }

            h2 {
                text-align: center;
                margin-bottom: 20px;
            }

            label {
                font-weight: bold;
                display: block;
                margin-top: 10px;
            }

            input, select, textarea {
                width: 100%;
                padding: 8px;
                margin-top: 5px;
                border-radius: 5px;
                border: 1px solid #ccc;
            }

            .gender input {
                width: auto;
            }

            button {
                width: 100%;
                padding: 10px;
                margin-top: 20px;
                background: #4facfe;
                border: none;
                color: white;
                font-size: 16px;
                border-radius: 5px;
                cursor: pointer;
            }

            button:hover {
                background: #007bff;
            }
        </style>
    </head>
    <body>

    <div class="container">
        <h2>Registration Form</h2>

        <form>
            <label>Full Name</label>
            <input type="text" required>

            <label>Father's Name</label>
            <input type="text">

            <label>Date of Birth</label>
            <input type="date">

            <label>Gender</label>
            <input type="radio" name="gender"> Male
            <input type="radio" name="gender"> Female
            <input type="radio" name="gender"> Other

            <label>Mobile Number</label>
            <input type="tel" required>

            <label>Email Address</label>
            <input type="email">

            <label>Address</label>
            <textarea rows="3"></textarea>

            <label>Qualification</label>
            <input type="text">

            <label>Experience (Years)</label>
            <input type="number">

            <button type="submit">Register</button>
        </form>
    </div>

    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
