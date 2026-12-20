from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy 16th Birthday Ramon</title>

<style>
*{box-sizing:border-box}
body{
 margin:0;
 background:#080808;
 color:white;
 font-family:Arial,sans-serif;
 text-align:center;
 overflow-x:hidden;
}
main{
 min-height:100vh;
 padding:45px 18px;
 display:flex;
 flex-direction:column;
 align-items:center;
 justify-content:center;
}
.gold{
 color:#ffd700;
 text-shadow:0 0 15px #b8860b;
}
.small{
 letter-spacing:4px;
 font-size:12px;
 color:#d8bd70;
}
h1{
 font-size:clamp(35px,9vw,65px);
 margin:18px 0;
}
h2{color:#f5d36b}
.number{
 font-size:120px;
 font-weight:900;
 color:#ffd700;
 text-shadow:0 0 35px #d4a000;
 animation:glow 2s infinite alternate;
}
@keyframes glow{
 from{transform:scale(1)}
 to{transform:scale(1.08);text-shadow:0 0 55px gold}
}
.cake{font-size:85px;margin:12px}
.card{
 width:100%;
 max-width:500px;
 padding:26px 20px;
 border:1px solid #bd982f;
 border-radius:20px;
 background:linear-gradient(145deg,#191919,#080808);
 box-shadow:0 0 25px #70520d;
 margin-top:20px;
}
p{
 line-height:1.8;
 color:#e5e5e5;
 font-size:16px;
}
button{
 background:linear-gradient(100deg,#a77908,#ffe58a);
 color:#171000;
 border:0;
 border-radius:30px;
 padding:15px 23px;
 margin:12px 5px;
 font-weight:bold;
 font-size:15px;
}
.signature{
 color:#ffd700;
 font-weight:bold;
 font-size:19px;
}
footer{
 color:#888;
 font-size:12px;
 margin-top:30px;
}
.confetti{
 position:fixed;
 top:-30px;
 z-index:-1;
 animation:fall linear infinite;
 pointer-events:none;
}
@keyframes fall{
 to{transform:translateY(110vh) rotate(500deg)}
}
</style>
</head>

<body>
<main>

<div class="small">✦ A SPECIAL BIRTHDAY CELEBRATION ✦</div>

<h1 class="gold">HAPPY BIRTHDAY</h1>

<h2>RAMON LEMARRON</h2>

<div class="number">16</div>

<div class="cake">🎂</div>

<div class="small">SIXTEEN YEARS OF POSSIBILITIES</div>

<div class="card">

<h2>Dear Ramon, ❤️</h2>

<p>
Today is a special day, and I want to wish you a
wonderful 16th birthday.
<br><br>
May this new chapter of your life bring you happiness,
good health, wisdom, success and countless opportunities.
May your dreams keep growing and may God guide you
in everything you do.
<br><br>
There is one memory of you that I will always remember:
the day we went for sports and later went to eat together.
It might have seemed like an ordinary day, but it became
a beautiful memory worth keeping. Sometimes, the simplest
moments become the ones we remember most.
<br><br>
As you celebrate 16 years, I wish you nothing but good
things in life. Keep smiling, keep growing and keep
being yourself.
<br><br>
<strong class="gold">Enjoy your special day, Ramon!</strong>
</p>

<div class="signature">
Your friend,<br>
LEVIS POWON ❤️
</div>

</div>

<button onclick="playMusic()" id="musicButton">
🎵 PLAY BIRTHDAY MUSIC
</button>

<button onclick="surprise()">
🎁 OPEN YOUR SURPRISE
</button>

<footer>
MADE WITH ❤️ BY LEVIS POWON
</footer>

</main>

<script>
let audioContext;
let musicPlaying=false;
let timer;

function playMusic(){
 if(musicPlaying)return;

 audioContext=new(window.AudioContext||window.webkitAudioContext)();
 musicPlaying=true;

 const notes=[523,587,659,523,698,659,587,523,440,494,523];

 let index=0;

 function nextNote(){
  if(!musicPlaying)return;

  const osc=audioContext.createOscillator();
  const gain=audioContext.createGain();

  osc.type="sine";
  osc.frequency.value=notes[index%notes.length];

  gain.gain.setValueAtTime(.10,audioContext.currentTime);
  gain.gain.exponentialRampToValueAtTime(
   .001,audioContext.currentTime+.32
  );

  osc.connect(gain);
  gain.connect(audioContext.destination);

  osc.start();
  osc.stop(audioContext.currentTime+.35);

  index++;
  timer=setTimeout(nextNote,400);
 }

 nextNote();
 document.getElementById("musicButton").textContent="🎵 MUSIC PLAYING";
}

function surprise(){
 alert("Ramon Lemarron! 🎂🎉 May your 16th year be full of happiness, success and beautiful memories. Best wishes from Levis Powon! ❤️");
}

const symbols=["✨","⭐","🎈","🎉"];

for(let i=0;i<35;i++){
 const item=document.createElement("div");
 item.className="confetti";
 item.textContent=symbols[i%4];
 item.style.left=Math.random()*100+"%";
 item.style.animationDuration=(5+Math.random()*7)+"s";
 item.style.animationDelay=Math.random()*8+"s";
 item.style.fontSize=(15+Math.random()*15)+"px";
 document.body.appendChild(item);
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
