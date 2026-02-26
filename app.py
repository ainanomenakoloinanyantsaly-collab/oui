import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Pour Diamondra ❤️", layout="centered")

html_code = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
body {
    margin: 0;
    padding: 0;
    background: linear-gradient(to bottom, #ffdde1, #ee9ca7);
    font-family: 'Segoe UI', cursive;
    overflow: hidden;
    text-align: center;
}

/* Nom animé */
.name {
    margin-top: 40px;
    font-size: 40px;
    color: #ff2e63;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 10px #ff4d6d; }
    to { text-shadow: 0 0 25px #ff004c, 0 0 40px #ff85a2; }
}

/* Coeurs */
.heart {
    position: fixed;
    top: -10px;
    animation: fall linear infinite;
}

@keyframes fall {
    to { transform: translateY(100vh); }
}

/* Enveloppe */
.envelope {
    position: relative;
    width: 300px;
    height: 200px;
    background: #fff;
    margin: 60px auto;
    border-radius: 10px;
    cursor: pointer;
    box-shadow: 0 10px 25px rgba(0,0,0,0.3);
}

.flap {
    position: absolute;
    width: 100%;
    height: 100px;
    background: #ff6f91;
    top: 0;
    left: 0;
    clip-path: polygon(0 0, 50% 100%, 100% 0);
    transition: transform 0.8s;
    transform-origin: top;
}

.open .flap {
    transform: rotateX(180deg);
}

.letter {
    position: absolute;
    width: 90%;
    height: 80%;
    background: #fff;
    top: 10px;
    left: 5%;
    border-radius: 8px;
    padding: 15px;
    box-sizing: border-box;
    overflow-y: auto;
}

#text {
    white-space: pre-wrap;
    font-size: 14px;
}
</style>
</head>
<body>

<h1 class="name">Diamondra 💖</h1>

<div class="envelope" onclick="openEnvelope(this)">
    <div class="flap"></div>
    <div class="letter">
        <div id="text"></div>
    </div>
</div>

<script>
const message = `Même Chérie oh? Azafady Raha toa ka Samy sahirana tam ity semaine ity.

Fa hainao fa bé adidy 🥺🥺 dia Miala tsiny indrindra ky fa itako itanao oe malahelo.

Miteny an ity ahi Satria manahy sao leo enao n'a kivy bé 🥲🥲🥲.

Dia Miala tsiny indrindra mimi ah 🥺 marina hoe occupé aky za fa taidido foana hoe tiako foana enaooo ar ts miova n'y fitiavako Anao 🥺🥺🥰🥰🥰

Dia mino ah ky chérie hoe tianao foana za ah 🥰🥰🥺

MBA mandalo Kely fotsiny aky Zao fa aza Léo.

Zay chérie ah bisouuuuuuu 🥰🥰🥰😍🥰😍🥰😍❤️😘 beeee 💖`;

let i = 0;
let started = false;

function typeWriter() {
    if (i < message.length) {
        document.getElementById("text").innerHTML += message.charAt(i);
        i++;
        setTimeout(typeWriter, 40);
    }
}

function openEnvelope(element) {
    element.classList.toggle("open");
    if (!started) {
        started = true;
        typeWriter();
    }
}

function createHeart() {
    const heart = document.createElement("div");
    heart.classList.add("heart");
    heart.innerHTML = "❤️";
    heart.style.left = Math.random() * 100 + "vw";
    heart.style.animationDuration = (Math.random() * 3 + 2) + "s";
    heart.style.fontSize = (Math.random() * 20 + 15) + "px";
    document.body.appendChild(heart);
    setTimeout(() => { heart.remove(); }, 5000);
}

setInterval(createHeart, 300);
</script>

</body>
</html>
"""

components.html(html_code, height=700, scrolling=False)
