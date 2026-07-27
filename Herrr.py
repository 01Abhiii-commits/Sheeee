from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Our Little Love Story ❤️</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background: linear-gradient(135deg, #ff758c, #ff7eb3, #ffb6c1);
                color: white;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                overflow-x: hidden;
            }

            /* Floating Hearts */

            .heart {
                position: fixed;
                bottom: -20px;
                font-size: 25px;
                animation: float 6s linear infinite;
                opacity: 0.8;
            }

            .heart:nth-child(1) {
                left: 10%;
                animation-delay: 1s;
            }

            .heart:nth-child(2) {
                left: 30%;
                animation-delay: 3s;
            }

            .heart:nth-child(3) {
                left: 50%;
                animation-delay: 2s;
            }

            .heart:nth-child(4) {
                left: 70%;
                animation-delay: 4s;
            }

            .heart:nth-child(5) {
                left: 90%;
                animation-delay: 1.5s;
            }

            @keyframes float {
                0% {
                    transform: translateY(0) rotate(0deg);
                    opacity: 0;
                }

                20% {
                    opacity: 1;
                }

                100% {
                    transform: translateY(-100vh) rotate(360deg);
                    opacity: 0;
                }
            }

            /* Main Card */

            .card {
                width: 90%;
                max-width: 700px;
                padding: 55px 40px;
                text-align: center;
                background: rgba(255, 255, 255, 0.18);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 30px;
                backdrop-filter: blur(15px);
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
                animation: appear 1.5s ease;
            }

            @keyframes appear {
                from {
                    opacity: 0;
                    transform: translateY(40px);
                }

                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            .heart-icon {
                font-size: 65px;
                animation: beat 1.2s infinite;
            }

            @keyframes beat {
                0%, 100% {
                    transform: scale(1);
                }

                50% {
                    transform: scale(1.2);
                }
            }

            h1 {
                font-size: 48px;
                margin: 15px 0;
            }

            h2 {
                font-size: 25px;
                font-weight: normal;
                margin-bottom: 25px;
            }

            p {
                font-size: 19px;
                line-height: 1.8;
                margin: 15px 0;
            }

            .button {
                display: inline-block;
                margin-top: 25px;
                padding: 16px 35px;
                background: white;
                color: #ff4f81;
                text-decoration: none;
                border-radius: 50px;
                font-size: 18px;
                font-weight: bold;
                transition: 0.3s;
                box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
                cursor: pointer;
                border: none;
            }

            .button:hover {
                transform: scale(1.08);
                box-shadow: 0 12px 25px rgba(0, 0, 0, 0.3);
            }

            #story {
                display: none;
                margin-top: 30px;
                animation: fadeIn 1s ease;
            }

            @keyframes fadeIn {
                from {
                    opacity: 0;
                }

                to {
                    opacity: 1;
                }
            }

            .love-letter {
                background: rgba(255, 255, 255, 0.15);
                padding: 25px;
                border-radius: 20px;
                margin-top: 20px;
            }

            .signature {
                font-size: 22px;
                margin-top: 25px;
                font-style: italic;
            }

            @media (max-width: 600px) {
                h1 {
                    font-size: 35px;
                }

                h2 {
                    font-size: 21px;
                }

                p {
                    font-size: 17px;
                }

                .card {
                    padding: 40px 25px;
                }
            }
        </style>
    </head>

    <body>

        <!-- Floating Hearts -->

        <div class="heart">❤️</div>
        <div class="heart">💖</div>
        <div class="heart">💕</div>
        <div class="heart">💗</div>
        <div class="heart">💘</div>

        <!-- Main Website -->

        <div class="card">

            <div class="heart-icon">❤️</div>

            <h1>Hey Rohini 💕</h1>

            <h2>Welcome to our little corner of the internet</h2>

            <p>
                Sometimes, a special person enters your life
                and makes everything feel a little more beautiful.
            </p>

            <p>
                For me, that person is <b>you</b>. ❤️
            </p>

            <button class="button" onclick="showStory()">
                Wanna Know More About Us? 💕
            </button>

            <div id="story">

                <div class="love-letter">

                    <h2>Our Little Story 💖</h2>

                    <p>
                        I don't know what the future holds,
                        but I know that every moment spent with you
                        is something I will always cherish.
                    </p>

                    <p>
                        From the smallest conversations
                        to the biggest memories,
                        every little thing becomes special
                        when it's with you.
                    </p>

                    <p>
                        You make me smile without even trying,
                        and somehow, just having you around
                        makes ordinary days feel extraordinary.
                    </p>

                    <p>
                        So here's to <b>us</b> —
                        to our memories,
                        our laughs,
                        our silly moments,
                        and all the beautiful moments
                        that are still waiting for us. ❤️
                    </p>

                    <div class="signature">
                        Forever yours,<br>
                        <b>Abhuuu ❤️</b>
                    <p>
                        <b>I LOVE YOU <-3000</b>
                    </p>
                    </div>

                </div>

            </div>

        </div>

        <script>

            function showStory() {

                var story = document.getElementById("story");

                if (story.style.display === "none" || story.style.display === "") {
                    story.style.display = "block";
                } else {
                    story.style.display = "none";
                }

            }

        </script>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
    
