from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>ECO POINT</title>
    </head>
    <body style="background:#eaf5ed; font-family:Arial; text-align:center; padding:50px;">
        <h1 style="color:#176b45;">🌱 ECO POINT</h1>
        <h2>Langkah kecil, dampak lebih besar.</h2>
        <p>Selamat datang di website ECO POINT!</p>
        <p>Gerakan Sekolah Peduli Lingkungan</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
