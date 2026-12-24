from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>For Mr Saha❤️</title>
    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <style>
        body {
            margin: 0;
            min-height: 100vh;
            background: radial-gradient(
                circle, #550020, #16000a
            );
            color: white;
            font-family: Georgia, serif;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            overflow-x: hidden;
        }

        .card {
            width: 85%;
            max-width: 500px;
            padding: 35px 20px;
            border-radius: 25px;
            background: rgba(255,255,255,0.08);
            border: 1px solid #ff416c;
            box-shadow: 0 0 30px #ff004466;
            z-index: 1;
        }

        h1 {
            color: #ff7899;
        }

        p {
            font-size: 19px;
            line-height: 1.8;
        }

        .heart {
            font-size: 80px;
            animation: beat 1s infinite;
        }

        @keyframes beat {
            50% { transform: scale(1.3); }
        }

        button {
            background: #ff416c;
            border: none;
            padding: 15px 25px;
            border-radius: 30px;
            color: white;
            font-size: 18px;
            cursor: pointer;
            margin: 20px 0;
        }

        #surprise {
            display: none;
        }

        .floating {
            position: fixed;
            bottom: -40px;
            pointer-events: none;
            animation: float 5s linear forwards;
        }

        @keyframes float {
            to {
                transform: translateY(-110vh);
                opacity: 0;
            }
        }
    </style>
</head>

<body>

    <div class="card">

        <h1>Hey, Mr Saha❤️</h1>

        <div class="heart">❤️</div>

        <p>
            I made this little corner of the internet
            just for you.
        </p>

        <button onclick="showSurprise()">
            Open your surprise 💌
        </button>

        <div id="surprise">

            <h1>I Love You ❤️</h1>

            <p>
                You are my favourite person,
                my comfort, and my happiness.
            </p>
            <p>
                I know you are a bit angry upon me,
                but I also know you love me a lot.
            </p>

            <p>
                No matter how far apart we are,
                my heart always feels close to you.
            </p>

            <p>
                Thank you for loving me,
                understanding me, and staying
                beside me.
            </p>

            <p>
                I want a beautiful future with you,
                Cuz I know that you are the best 
                life partner.
            </p>
            <p>
                And yes ofcourse it was my last mistake
                from next time I won't give you any 
                chance to complain..
            </p>
            <p> 
                I love you Sona 😘
            </p>

            <h2>I am Forever yours ❤️</h2>

        </div>

    </div>

    <script>

        function showSurprise() {
            document.getElementById("surprise")
                    .style.display = "block";

            for(let i = 0; i < 30; i++) {
                setTimeout(createHeart, i * 100);
            }
        }

        function createHeart() {
            const heart = document.createElement("div");

            heart.className = "floating";

            const hearts = ["❤️", "💖", "💗", "💕"];

            heart.innerText = hearts[
                Math.floor(Math.random() * hearts.length)
            ];

            heart.style.left = Math.random() * 100 + "vw";
            heart.style.fontSize =
                (20 + Math.random() * 30) + "px";

            document.body.appendChild(heart);

            setTimeout(() => heart.remove(), 5000);
        }

        setInterval(createHeart, 1000);

    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True)