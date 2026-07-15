import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Daily UI Calculator",
    page_icon="🧮",
    layout="wide"
)

html = """
<!DOCTYPE html>
<html>
<head>

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:'Poppins',sans-serif;
}

html,body{
height:100%;
width:100%;
overflow:hidden;
}

body{

display:flex;
justify-content:center;
align-items:center;

background:
radial-gradient(circle at top left,#1E3A8A 0%,transparent 35%),
radial-gradient(circle at bottom right,#312E81 0%,transparent 30%),
linear-gradient(135deg,#081120,#0F172A,#1E293B);

}

/* ---------- Background Shapes ---------- */

.logo{

position:absolute;

top:40px;
left:70px;

font-size:68px;
font-weight:700;

color:rgba(255,255,255,.08);

letter-spacing:3px;

user-select:none;

}

.circle{

position:absolute;

left:80px;
bottom:120px;

width:220px;
height:220px;

border-radius:50%;

border:2px solid rgba(255,255,255,.05);

box-shadow:
0 0 80px rgba(99,102,241,.08);

}

.square{

position:absolute;

right:90px;
bottom:80px;

width:180px;
height:180px;

border-radius:30px;

border:2px solid rgba(255,255,255,.05);

transform:rotate(18deg);

}

.triangle{

position:absolute;

right:240px;
top:140px;

width:0;
height:0;

border-left:45px solid transparent;
border-right:45px solid transparent;

border-bottom:80px solid rgba(255,255,255,.05);

transform:rotate(18deg);

}

/* ---------- Calculator ---------- */

.card{

width:430px;

padding:35px;

border-radius:32px;

background:
linear-gradient(
180deg,
rgba(255,255,255,.08),
rgba(255,255,255,.03)
);

backdrop-filter:blur(30px);

border:1px solid rgba(255,255,255,.08);

box-shadow:
0 35px 70px rgba(0,0,0,.45),
0 0 80px rgba(99,102,241,.08);

transition:.4s;

}

.card:hover{

transform:translateY(-8px);

box-shadow:
0 50px 90px rgba(0,0,0,.55),
0 0 120px rgba(99,102,241,.15);

}

/* ---------- Display ---------- */

.display{

padding-bottom:22px;

border-bottom:1px solid rgba(255,255,255,.08);

margin-bottom:28px;

}

.history{

height:26px;

font-size:17px;

color:#94A3B8;

text-align:right;

letter-spacing:2px;

opacity:.9;

}

.answer{

font-size:74px;

font-weight:700;

color:white;

text-align:right;

transition:.2s ease;

animation:fade .25s;

}

@keyframes fade{

0%{

opacity:.4;
transform:translateY(10px);

}

100%{

opacity:1;
transform:translateY(0);

}
}







/* ---------- Grid ---------- */

.grid{

display:grid;

grid-template-columns:repeat(4,1fr);

gap:15px;

}

/* ---------- Buttons ---------- */

.btn{

height:78px;

border:none;

border-radius:24px;

cursor:pointer;

font-size:26px;

font-weight:600;

background:
linear-gradient(180deg,#334155,#273449);

color:white;

transition:.2s;

box-shadow:

inset 0 1px rgba(255,255,255,.06),

0 12px 20px rgba(0,0,0,.35);

}

.btn:hover{

transform:translateY(-4px);

box-shadow:

0 18px 35px rgba(0,0,0,.45);

}

.btn:active{

transform:scale(.94);

}

.btn:hover{

transform:translateY(-4px);

background:#334155;

box-shadow:

0 15px 28px rgba(0,0,0,.40);

}

.btn:active{

transform:scale(.95);

}

/* Number Buttons */

.number{

background:#273449;

}

/* Top Row */

.function{

background:#374151;

color:#E2E8F0;

}

/* Operators */

.operator{

background:
linear-gradient(135deg,#6366F1,#7C3AED);

color:white;

}

.operator:hover{

filter:brightness(1.1);

}

/* Equal */

.equal{

background:
linear-gradient(135deg,#8B5CF6,#6366F1);

border-radius:50%;

font-size:34px;

font-weight:700;

box-shadow:

0 10px 30px rgba(99,102,241,.5);

}

.equal:hover{

transform:scale(1.08);

}

/* Zero */

.zero{

grid-column:span 2;

border-radius:22px;

}

/* Glow Animation */

.card:hover{

box-shadow:

0 45px 70px rgba(0,0,0,.55),

0 0 80px rgba(99,102,241,.12);

transition:.4s;

}

</style>

</head>

<body>

<div class="logo">
Daily UI
</div>

<div class="circle"></div>

<div class="square"></div>

<div class="triangle"></div>

<div class="card">

<div class="display">

<div class="history" id="history">
</div>

<div class="answer" id="answer">
0
</div>

</div>

<div class="grid">

<button class="btn function">C</button>

<button class="btn">+/-</button>

<button class="btn function">%</button>

<button class="btn operator">÷</button>

<button class="btn number">7</button>

<button class="btn number">8</button>

<button class="btn number">9</button>

<button class="btn operator">×</button>

<button class="btn number">4</button>

<button class="btn number">5</button>

<button class="btn number">6</button>

<button class="btn operator">−</button>

<button class="btn number">1</button>

<button class="btn number">2</button>

<button class="btn number">3</button>

<button class="btn operator">+</button>

<button class="btn zero number">0</button>

<button class="btn">.</button>

<button class="btn equal">=</button>

</div>

</div>
<script>
document.addEventListener("keydown",(e)=>{

const key=e.key;

if("0123456789".includes(key)){
expression+=key;
updateDisplay();
}

if(key==="+"){
expression+="+";
updateDisplay();
}

if(key==="*"){
expression+="*";
updateDisplay();
}

if(key==="-"){
expression+="-";
updateDisplay();
}

if(key==="/"){
expression+="/";
updateDisplay();
}

if(key==="."){
expression+=".";
updateDisplay();
}

if(key==="Enter"){
document.querySelector(".equal").click();
}

if(key==="Escape"){
expression="";
updateDisplay();
}

if(key==="Backspace"){

expression=expression.slice(0,-1);

updateDisplay();

}

});

let expression = "";

const answer = document.getElementById("answer");
const history = document.getElementById("history");

function updateDisplay(){

    history.innerHTML = expression
        .replace(/\*/g,"×")
        .replace(/\//g,"÷");

    if(expression===""){
        answer.innerHTML="0";
        return;
    }

    try{

        let result = Function('"use strict"; return (' + expression + ')')();

        if(result!==undefined){

            if(Number.isInteger(result))
                answer.innerHTML=result;
            else
                answer.innerHTML=parseFloat(result.toFixed(8));

        }

    }

    catch(e){

    }

}

document.querySelectorAll(".btn").forEach(btn=>{

    btn.addEventListener("click",()=>{

        let value = btn.innerText;

        switch(value){

            case "C":

                expression="";
                answer.innerHTML="0";
                history.innerHTML="";
                break;

            case "=":

                try{

                    let result=Function('"use strict";return ('+expression+')')();

                    if(Number.isInteger(result))
                        result=result.toString();
                    else
                        result=parseFloat(result.toFixed(8)).toString();

                    expression=result;

                    answer.innerHTML=result;

                    history.innerHTML="";

                }

                catch{

                    answer.innerHTML="Error";

                    setTimeout(()=>{

                        expression="";
                        answer.innerHTML="0";
                        history.innerHTML="";

                    },1000);

                }

                break;

            case "×":

                expression+="*";
                updateDisplay();
                break;

            case "⌫":

expression=expression.slice(0,-1);

updateDisplay();

break;

            case "÷":

                expression+="/";
                updateDisplay();
                break;

            case "+":

                expression+="+";
                updateDisplay();
                break;

            case "−":

                expression+="-";
                updateDisplay();
                break;

            case "%":

                try{

                    let result=Function('"use strict";return ('+expression+')')();

                    expression=(result/100).toString();

                    updateDisplay();

                }

                catch{}

                break;

            case "+/-":

                try{

                    let result=Function('"use strict";return ('+expression+')')();

                    expression=(-result).toString();

                    updateDisplay();

                }

                catch{}

                break;

            default:

                expression+=value;
                updateDisplay();

        }

    });

});

</script>

</body>

</html>
"""
components.html(
    html,
    height=900,
    scrolling=False,
)
