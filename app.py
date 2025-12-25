from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <title>Portofolio</title>
        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background-color: #000;
            }

            /* HEADER TRANSPARAN */
            .box {
                background-color: rgba(0,0,0,0.3); /* transparan */
                height:90px;
                display:flex;
                align-items:center;
                justify-content:space-between;
                padding:0 40px;
                box-shadow:0 4px 10px rgba(0,0,0,0.5);
                position:sticky;
                top:0;
                z-index:1000;
            }
            .box h1 { color:#fff; margin:0; }
            .menu a {
                text-decoration:none;
                margin-left:25px;
                font-weight:bold;
                color:#fff;
                position:relative;
                padding-bottom:5px;
                opacity:0;
                transform:translateX(-20px);
                transition: all 0.6s ease-out;
            }
            .menu a.show { opacity:1; transform:translateX(0);}
            .menu a::after {
                content:'';
                position:absolute;
                width:0%;
                height:2px;
                bottom:0;
                left:0;
                background-color:#66a6ff;
                transition:width 0.3s;
            }
            .menu a:hover::after { width:100%; }

            #home, #introduction, #tools { scroll-margin-top:120px; }

            /* HERO */
            .hero {
                display:flex;
                align-items:center;
                justify-content:space-between;
                padding:140px 200px;
                background: radial-gradient(circle at top, rgba(0,0,0,0.85), transparent 55%), radial-gradient(circle at bottom, rgba(0,140,255,0.45), transparent 60%), linear-gradient(to bottom, #000, #001f3f);
                color:#fff;
            }
            .hero-text h1 { font-size:48px; margin:0; }
            .hero-text h4 { color:#cce7ff; margin:0 0 20px 0; }
            .neon-text { color:#eaffff; text-shadow:0 0 8px #66a6ff,0 0 16px #66a6ff,0 0 32px #66a6ff,0 0 64px #89f7fe,0 0 96px #89f7fe; }
            .slide-up { opacity:0; transform:translateY(40px); animation: slideUp 1s forwards; }
            .slide-up:nth-child(1) { animation-delay:0.2s; }
            .slide-up:nth-child(2) { animation-delay:0.5s; }
            .slide-up:nth-child(3) { animation-delay:0.8s; }
            @keyframes slideUp { to { opacity:1; transform:translateY(0); } }

            .small-circle-container { display:flex; gap:15px; margin-top:20px; }
            .small-circle {
                width:42px; height:42px; border-radius:50%;
                background:rgba(255,255,255,0.1);
                backdrop-filter:blur(6px);
                display:flex; align-items:center; justify-content:center;
                box-shadow:0 0 10px rgba(102,166,255,0.6),0 0 20px rgba(102,166,255,0.4);
                opacity:0; transform:translateY(-40px); animation:slideDown 0.8s forwards;
            }
            .small-circle:nth-child(1){animation-delay:0.3s;}
            .small-circle:nth-child(2){animation-delay:0.5s;}
            .small-circle:nth-child(3){animation-delay:0.7s;}
            @keyframes slideDown { to { opacity:1; transform:translateY(0); } }
            .small-circle img { width:22px; }

            .hero-circle-img, .circle-img {
                width:230px; height:230px; border-radius:50%;
                object-fit:cover;
                box-shadow:0 0 20px #66a6ff,0 0 40px #66a6ff,0 0 80px rgba(102,166,255,0.8);
                transform: scale(0) translateY(40px);
                opacity:0;
                transition: transform 1s ease-out, opacity 1s ease-out;
            }

            .section-blue {
                background:linear-gradient(to bottom,#001f3f,#003366);
                color:#fff;
                padding:60px 200px;
                margin:0;
            }
            .section-blue h1 {
                font-size:36px;
                text-align:center;
                margin-bottom:50px;
                color:#eaffff;
                text-shadow:0 0 8px #66a6ff,0 0 16px #66a6ff,0 0 32px #66a6ff,0 0 64px #89f7fe,0 0 96px #89f7fe;
                opacity:0; transform:translateY(40px);
                transition: transform 1s ease-out, opacity 1s ease-out;
            }
            
            .section-blue .intro-content {
                display:flex; justify-content:center; align-items:center;
                gap:40px; flex-wrap:wrap; margin-bottom:60px;
            }
            .intro-text { max-width:500px; font-size:16px; line-height:1.7; opacity:0; transform:translateX(0); transition: all 1s ease-out; }
            .intro-text.active { opacity:1; transform:translateX(40px); }

            .tools-box {
    width:92px;
    height:60px;
    border-radius:14px;
    background: rgba(102,166,255,0.15);
    border:2px solid rgba(102,166,255,0.4);
    backdrop-filter:blur(6px);
    box-shadow:0 6px 12px rgba(0,0,0,0.2);
    display:flex;
    align-items:center;
    justify-content:center;
    margin:10px;
    position:relative;
    cursor:pointer;
    overflow: visible; /* ✅ PENTING: biar tooltip kelihatan */
}

            .tools-box img { width:28px; }
           .tooltip {
    position:absolute;
    bottom:75px;
    background:rgba(102,166,255,0.95);
    color:#fff;
    padding:6px 10px;
    border-radius:6px;
    font-size:12px;
    font-weight:bold;
    opacity:0;
    pointer-events:none;
    white-space:nowrap;
    text-align:center;
    transform:translateY(10px);
    transition:all 0.3s ease;
    box-shadow:0 4px 12px rgba(102,166,255,0.6);
}

/* Saat hover muncul */
.tools-box:hover .tooltip {
    opacity:1;
    transform:translateY(0);
}


            /* Animasi Tools & Technologies */
            @keyframes slideFromLeft { from {opacity:0; transform:translateX(-50px);} to {opacity:1; transform:translateX(0);} }
            @keyframes slideFromRight { from {opacity:0; transform:translateX(50px);} to {opacity:1; transform:translateX(0);} }

          .tools-column-left,
.tools-column-right {
    opacity:0;
}


            #tools {
                color:#eaffff; font-weight:bold; text-align:center;
                text-shadow:0 0 8px #66a6ff,0 0 16px #66a6ff,0 0 32px #66a6ff,0 0 64px #89f7fe,0 0 96px #89f7fe;
                margin:80px 0 40px 0;
            }
            .bottom-section { text-align:center; padding:60px 0; }
            .tools-row { display:flex; justify-content:center; gap:10px; flex-wrap:wrap; }
            .tools-container { display:flex; justify-content:center; flex-wrap:wrap; gap:100px; }

            /* === OVERRIDE JARAK TOOLS & TECHNOLOGIES (TANPA GANTI SEMUA) === */

/* Naikkan judul Tools & Technologies */
#tools {
    margin: 40px 0 25px 0 !important;
}

/* Kurangi tinggi section biru */
.section-blue {
    padding-top: 40px !important;
    padding-bottom: 40px !important;
}

/* Rapatkan jarak Tools & Technologies */
.tools-container {
    gap: 50px !important;
}

/* === SALJU === */
#snow {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none; /* tidak ganggu klik */
    z-index: 1;
}


        </style>
    </head>
    <body>
    <body>
<canvas id="snow"></canvas>

   <audio id="bg-music" loop>
    <source src="{{ url_for('static', filename='bg-music.mp4') }}">

</audio>


        <div class="box">
            <h1>Sanzz Dev</h1>
            <div class="menu">
                <a href="#home">Home</a>
                <a href="#introduction">Introduction</a>
                <a href="#tools">Tools & Technologies</a>
            </div>
        </div>

        <!-- HERO -->
        <div class="hero" id="home">
            <div class="hero-text">
                <h4 class="slide-up">Hi, world I'm</h4>
                <h1 class="neon-text slide-up">Sausan Nabilah Caesa Janji Putri</h1>
                <h4 class="slide-up">Welcome to My Personal Website</h4>
               <div class="small-circle-container">

    <!-- Instagram -->
    <div class="small-circle">
        <a href="https://www.instagram.com/mbak_sausan?igsh=MWRpaTM2MXhhMTVzcA==" target="_blank">
            <img src="https://cdn-icons-png.flaticon.com/512/2111/2111463.png">
        </a>
    </div>

    <!-- TikTok -->
    <div class="small-circle">
        <a href="https://www.tiktok.com/@snzzzzxx?_r=1&_t=ZS-92WHkeYTnfe" target="_blank">
            <img src="https://cdn-icons-png.flaticon.com/512/3046/3046121.png">
        </a>
    </div>

    <!-- (Opsional) WhatsApp / icon lain -->
    <div class="small-circle">
    <a href="https://wa.me/6281230662365" target="_blank">
        <img src="https://cdn-icons-png.flaticon.com/512/733/733585.png">
        </a>
    </div>

</div>

            </div>
            <img src="https://i.pinimg.com/736x/e7/dc/ec/e7dcec324ab5d0e63f7ecd0d3cbf7fd1.jpg" alt="sausan" class="hero-circle-img">
        </div>

        <!-- INTRODUCTION -->
        <div class="section-blue" id="introduction">
            <h1>INTRODUCTION</h1>
            <div class="intro-content">
                <img src="https://i.pinimg.com/736x/e7/dc/ec/e7dcec324ab5d0e63f7ecd0d3cbf7fd1.jpg" alt="intro-circle" class="circle-img">
                <div class="intro-text">
                    Hello, my name is Sausan Nabilah Caesa Janji Putri, and you can call me Sausan.
                    I am a student at SMK Negeri 6 Malang, majoring in Software Engineering.
                    I have a strong interest in programming and web development.
                </div>
            </div>

            <!-- TOOLS & TECHNOLOGIES -->
            <h2 id="tools" class="slide-up" style="text-align:center; color:#eaffff; margin-bottom:30px; font-size:48px;">Tools & Technologies</h2>
            <div class="tools-container">
                <div class="tools-column-left">
                    <h3 style="text-align:center; color:#66a6ff; margin-bottom:20px;">Tools</h3>
                    <div class="tools-row">
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg"><div class="tooltip">VS Code</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/visualstudio/visualstudio-plain.svg"><div class="tooltip">Visual Studio 2022</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg"><div class="tooltip">GitHub</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postman/postman-original.svg"><div class="tooltip">Postman</div></div>
                    </div>
                </div>
                <div class="tools-column-right">
                    <h3 style="text-align:center; color:#66a6ff; margin-bottom:20px;">Technologies</h3>
                    <div class="tools-row">
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg"><div class="tooltip">HTML</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg"><div class="tooltip">CSS</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg"><div class="tooltip">JavaScript</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg"><div class="tooltip">Python</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/php/php-original.svg"><div class="tooltip">PHP</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg"><div class="tooltip">React</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/laravel/laravel-original.svg"><div class="tooltip">Laravel</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nodejs/nodejs-original.svg"><div class="tooltip">Node.js</div></div>
                        <div class="tools-box"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bootstrap/bootstrap-original.svg"><div class="tooltip">Bootstrap</div></div>
                    </div>
                </div>
            </div>

            <div class="bottom-section">
                <p>© 2025 Sanzz Dev. All rights reserved.</p>
            </div>
        </div>
   <script>
   /* ===================== SALJU ===================== */
const canvas = document.getElementById("snow");
const ctx = canvas.getContext("2d");

let w = canvas.width = window.innerWidth;
let h = canvas.height = window.innerHeight;

let flakes = [];

function createSnow() {
    flakes = [];
    for (let i = 0; i < 120; i++) {
        flakes.push({
            x: Math.random() * w,
            y: Math.random() * h,
            r: Math.random() * 3 + 1,
            d: Math.random() * 1 + 0.5
        });
    }
}

function drawSnow() {
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "rgba(255,255,255,0.8)";
    ctx.beginPath();
    for (let i = 0; i < flakes.length; i++) {
        let f = flakes[i];
        ctx.moveTo(f.x, f.y);
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2, true);
    }
    ctx.fill();
    moveSnow();
}

function moveSnow() {
    for (let i = 0; i < flakes.length; i++) {
        let f = flakes[i];
        f.y += Math.pow(f.d, 2) + 1;
        f.x += Math.sin(f.y * 0.01);

        if (f.y > h) {
            flakes[i] = {
                x: Math.random() * w,
                y: 0,
                r: f.r,
                d: f.d
            };
        }
    }
}

function animateSnow() {
    drawSnow();
    requestAnimationFrame(animateSnow);
}

window.addEventListener("resize", () => {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    createSnow();
});

createSnow();
animateSnow();
/* ===================== MUSIK ===================== */
const music = document.getElementById('bg-music');
music.volume = 0.2;
document.addEventListener('click', () => music.play(), { once:true });

/* ===================== MENU ANIMATION ===================== */
window.addEventListener('load', () => {
    document.querySelectorAll('.menu a').forEach((link,i)=>{
        setTimeout(()=>link.classList.add('show'), i*200);
    });

    const heroImg = document.querySelector('.hero-circle-img');
    setTimeout(() => {
        heroImg.style.transform = 'scale(1) translateY(0)';
        heroImg.style.opacity = '1';
    }, 500);

    animateIntroSection();
    animateToolsSection();
});

/* ===================== HELPER ===================== */
function isInViewport(el){
    const r = el.getBoundingClientRect();
    return r.top < window.innerHeight && r.bottom >= 0;
}

/* ===================== INTRO ===================== */
function animateIntroSection(){
    const section = document.getElementById('introduction');
    if(!isInViewport(section)) return;

    const introText = section.querySelector('.intro-text');
    const img = section.querySelector('.circle-img');
    const title = section.querySelector('h1');

    introText.style.opacity=0;
    introText.style.transform='translateX(0)';
    img.style.opacity=0;
    img.style.transform='scale(0) translateY(40px)';
    title.style.opacity=0;
    title.style.transform='translateY(40px)';

    setTimeout(()=>{ title.style.opacity=1; title.style.transform='translateY(0)'; },300);
    setTimeout(()=>{ introText.style.opacity=1; introText.style.transform='translateX(40px)'; },600);
    setTimeout(()=>{ img.style.opacity=1; img.style.transform='scale(1) translateY(0)'; },900);
}

/* ===================== TOOLS (FIX TOTAL) ===================== */
function animateToolsSection(force=false){
    const section = document.getElementById('tools');
    if(!force && !isInViewport(section)) return;

    const left = document.querySelector('.tools-column-left');
    const right = document.querySelector('.tools-column-right');

    /* RESET TOTAL */
    left.style.animation='none';
    right.style.animation='none';

    left.style.opacity=0;
    right.style.opacity=0;
    left.style.transform='translateX(-80px)';
    right.style.transform='translateX(80px)';

    void left.offsetWidth;
    void right.offsetWidth;

    /* PLAY ULANG */
    left.style.animation='slideFromLeft 1s ease forwards';
    right.style.animation='slideFromRight 1s ease forwards';
}

/* ===================== SCROLL ===================== */
window.addEventListener('scroll', animateIntroSection);
window.addEventListener('scroll', animateToolsSection);
    
/* ===================== MENU CLICK ===================== */
document.querySelector('.menu a[href="#introduction"]').addEventListener('click',e=>{
    e.preventDefault();
    document.getElementById('introduction').scrollIntoView({behavior:'smooth'});
    setTimeout(animateIntroSection,500);
});

document.querySelector('.menu a[href="#tools"]').addEventListener('click',e=>{
    e.preventDefault();
    document.getElementById('tools').scrollIntoView({behavior:'smooth'});
    setTimeout(()=>animateToolsSection(true),700);
});
</script>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
