from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <html>
    <head>
        <title>Registration Form</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(to right, #4facfe, #00f2fe);
            }
            .container {
                width: 400px;
                margin: 50px auto;
                background: white;
                padding: 20px;
                border-radius: 10px;
            }
            input, textarea {
                width: 100%;
                margin-top: 8px;
                padding: 8px;
            }
            button {
                margin-top: 15px;
                padding: 10px;
                width: 100%;
                background: blue;
                color: white;
                border: none;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h2>Registration Form</h2>

            <form>
                Name:<input type="text"><br>
                Email:<input type="email"><br>
                Mobile:<input type="tel"><br>
                Address:<textarea></textarea><br>
                <button type="submit">Register</button>
            </form>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
