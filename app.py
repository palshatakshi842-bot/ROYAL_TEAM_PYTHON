from flask import Flask, render_template_string

app = Flask(__name__)

BIG_BONUS = [
(1,5,1000,100),
(2,20,4000,300),
(3,40,8000,400),
(4,90,18000,1000),
(5,190,38000,2000),
(6,390,78000,4000),
(7,890,178000,10000),
(8,1890,378000,20000),
(9,3890,778000,40000),
(10,8890,1778000,100000),
(11,23890,4778000,300000),
(12,53890,10778000,600000),
(13,113890,22778000,1200000),
(14,263890,52778000,3000000),
(15,763890,152778000,10000000),
(16,1763890,352778000,20000000)
]

TRADE_BONUS = [
(5,2500,"Rs. 1,000/- Bluetooth Neckband"),
(30,15000,"Rs. 2,500/- Watch"),
(80,40000,"Rs. 5,000/- Sport Shoes"),
(180,90000,"Rs. 10,000/- Mobile Phone"),
(430,215000,"Rs. 50,000/- Laptop"),
(930,465000,"Rs. 1,00,000/- Bike"),
(1930,965000,"Rs. 2,00,000/- Bullet Bike"),
(3930,1965000,"Rs. 4,00,000/- Alto Car"),
(8930,4465000,"Rs. 10,00,000/- Brezza Car"),
(23930,11965000,"Rs. 40,00,000/- BMW Car")
]

SERVICES = [
("📱","Mobile Recharge","Mobile recharge services."),
("📺","DTH Recharge","DTH recharge services.")
]

CLUBS = [
("Silver Club","200 x 10","Rs. 2,000"),
("Gold Club","400 x 10","Rs. 4,000"),
("Platinum Club","800 x 10","Rs. 8,000"),
("Diamond Club","1,600 x 10","Rs. 16,000"),
("Crown Diamond","3,200 x 10","Rs. 32,000"),
("Crown Director","6,400 x 10","Rs. 64,000")
]

ROYALTIES = [
("Silver Club C.T.O","1%"),
("Gold Club C.T.O","2%"),
("Platinum Club C.T.O","3%"),
("Diamond Club C.T.O","4%"),
("Crown Diamond C.T.O","5%"),
("Crown Director Club","Rs. 5,000 up to 10 days fixed royalty")
]

INCOMES = [
"Direct Income",
"Matching Income",
"Auto App 6 AI Income",
"Trade AI Matching Income",
"Big Bonus Income",
"Trade AI Reward Income",
"Promotion Income",
"Club Income",
"Royalty Income"
]

ROADMAP = [
"Mobile Recharge Service",
"Working Income",
"Non working",
"Auto App 6 AI Trading",
"Digital Service",
"Re-purchase, Generation Plan"
]

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>ROYAL TEAM | Official Website</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    background: #070b18;
    color: white;
    font-family: Arial, sans-serif;
}

nav {
    background: #0b1428;
    padding: 20px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    position: sticky;
    top: 0;
    z-index: 1000;
    border-bottom: 1px solid #164a70;
}

.logo {
    font-size: 27px;
    color: #00d9ff;
    font-weight: bold;
    letter-spacing: 2px;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 8px;
    font-size: 13px;
}

nav a:hover {
    color: #00d9ff;
}

.hero {
    min-height: 85vh;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-direction: column;
    text-align: center;
    padding: 30px;
    background: radial-gradient(circle, #17436d, #070b18 70%);
}

.hero small {
    color: #00d9ff;
    letter-spacing: 5px;
}

.hero h1 {
    font-size: clamp(38px, 7vw, 78px);
    margin: 25px 0;
}

.hero span, .blue {
    color: #00d9ff;
}

.hero p {
    color: #b6c7da;
    font-size: 19px;
}

.btn {
    display: inline-block;
    background: #00d9ff;
    color: #06101c;
    padding: 14px 25px;
    text-decoration: none;
    font-weight: bold;
    border-radius: 5px;
    margin-top: 20px;
    border: none;
    cursor: pointer;
}

section {
    padding: 80px 8%;
    text-align: center;
}

.dark {
    background: #0b1428;
}

.title {
    font-size: 35px;
    margin-bottom: 25px;
}

.desc {
    max-width: 850px;
    margin: auto;
    color: #b6c7da;
    line-height: 1.9;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 22px;
    margin-top: 40px;
}

.card {
    background: #101d33;
    border: 1px solid #244866;
    padding: 30px 22px;
    border-radius: 10px;
    transition: .3s;
}

.card:hover {
    transform: translateY(-5px);
    border-color: #00d9ff;
}

.card h3 {
    color: #00d9ff;
    margin-bottom: 15px;
}

.card p {
    color: #b6c7da;
    line-height: 1.8;
    font-size: 14px;
    margin: 6px 0;
}

.icon {
    font-size: 40px;
    margin-bottom: 18px;
}

.price {
    color: #00d9ff;
    font-size: 27px;
    margin: 15px 0;
}

.table-wrap {
    overflow-x: auto;
    margin: 35px auto;
    max-width: 1100px;
}

table {
    width: 100%;
    border-collapse: collapse;
    min-width: 550px;
    background: #101d33;
}

th, td {
    padding: 15px;
    border: 1px solid #284563;
    text-align: center;
    font-size: 14px;
}

th {
    color: #00d9ff;
    background: #123456;
}

tr:hover {
    background: #18324d;
}

.note {
    color: #a9bacd;
    font-size: 13px;
    line-height: 1.8;
    margin-top: 20px;
}

footer {
    background: #040916;
    padding: 40px 20px;
    text-align: center;
    color: #a9bacd;
    line-height: 2;
}

footer span {
    color: #00d9ff;
}

@media(max-width:700px) {
    nav {
        flex-direction: column;
        gap: 15px;
    }

    nav div:last-child {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
    }

    section {
        padding: 60px 5%;
    }
}
</style>
</head>

<body>

<nav>
    <div class="logo">ROYAL TEAM.</div>
    <div>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#services">Services</a>
        <a href="#mission">Mission</a>
        <a href="#projects">Projects</a>
        <a href="#plans">Plans</a>
        <a href="#contact">Contact</a>
    </div>
</nav>

<section class="hero" id="home">
    <small>WELCOME TO ROYAL TEAM</small>
    <h1>THE SKY IS THE LIMIT<br>
    <span>FOR YOUR SUCCESS</span></h1>
    <p>Serving new heights to life</p>
    <a href="#about" class="btn">EXPLORE MORE</a>
</section>

<section id="about">
    <h2 class="title">COMPANY <span class="blue">OVERVIEW</span></h2>

    <p class="desc">
    Royal Team describes itself as a network trading company
    in the Telecom industry operating through technology
    to provide services like Mobile Recharge at reasonable
    prices, allowing members to offer services and recruit
    consumers/distributors.
    </p>

    <p class="desc" style="margin-top:20px">
    Tagline: The Sky Is The Limit For Your Success
    <br>
    Motto: Serving new heights to life
    </p>
</section>

<section class="dark" id="services">
    <h2 class="title">OUR <span class="blue">SERVICES</span></h2>

    <div class="grid">
    {% for icon,name,detail in services %}
        <div class="card">
            <div class="icon">{{icon}}</div>
            <h3>{{name}}</h3>
            <p>{{detail}}</p>
        </div>
    {% endfor %}
    </div>
</section>

<section id="mission">
    <h2 class="title">MISSION & <span class="blue">VISION</span></h2>

    <div class="grid">
        <div class="card">
            <h3>MISSION</h3>
            <p>
            To contribute to the global community through
            the daily application of RYTHM
            (Raise Yourself To Help Mankind) by combining
            an entrepreneurial business opportunity
            with life-enhancing products.
            </p>
        </div>

        <div class="card">
            <h3>VISION</h3>
            <p>
            To be a global e-commerce leader within the
            direct selling industry using online services
            (recharge) and building network marketing communities.
            </p>
        </div>
    </div>
</section>

<section class="dark">
    <h2 class="title">CORE <span class="blue">VALUES</span></h2>

    <div class="grid">
        <div class="card">
            <h3>INTEGRITY</h3>
            <p>Truth above all; integrity in thought, word, and action.</p>
        </div>

        <div class="card">
            <h3>SERVICE</h3>
            <p>Serve to lead and lead to serve.</p>
        </div>

        <div class="card">
            <h3>SUSTAINABILITY</h3>
            <p>Caretakers for the next generation; leadership to inspire and nurture entrepreneurial passion.</p>
        </div>
    </div>

    <p class="note">Core Values inspired by Mahatma Gandhi.</p>
</section>

<section id="projects">
    <h2 class="title">ADDITIONAL PORTALS & <span class="blue">PROJECTS</span></h2>

    <div class="grid">
        <div class="card">
            <h3>EDUCATION PORTAL</h3>
            <p>India's Most Trusted Education Portal (with Networking)</p>
        </div>

        <div class="card">
            <h3>TRADING PROJECT</h3>
            <p>Stocks, bonds, commodities, currencies, derivatives</p>
        </div>
    </div>
</section>

<section class="dark">
    <h2 class="title">PLAN <span class="blue">ROAD MAP</span></h2>

    <div class="grid">
    {% for item in roadmap %}
        <div class="card">
            <h3>{{loop.index}}</h3>
            <p>{{item}}</p>
        </div>
    {% endfor %}
    </div>
</section>

<section id="plans">
    <h2 class="title">PACKAGES & <span class="blue">HOW TO START</span></h2>

    <div class="grid">
        <div class="card">
            <h3>PACKAGE – 01</h3>
            <h2 class="price">Rs. 2,100/-</h2>
            <p>Active ID Only</p>
            <p>Includes Mobile Recharge up to Rs. 349/-</p>
            <p>To get 12 recharges, it is compulsory to complete 2 direct left and right positions.</p>
        </div>

        <div class="card">
            <h3>UPGRADE PACKAGE</h3>
            <h2 class="price">Rs. 10,000/-</h2>
            <p>Super Trade Stack</p>
            <p>Withdrawal any time</p>
            <p>Surrender any time</p>
            <p>6% Monthly Return (as stated in the supplied plan; not independently verified or guaranteed).</p>
        </div>
    </div>
</section>

<section class="dark">
    <h2 class="title">9 TYPES OF <span class="blue">INCOME</span></h2>

    <div class="grid">
    {% for item in incomes %}
        <div class="card">
            <h3>{{loop.index}}</h3>
            <p>{{item}}</p>
        </div>
    {% endfor %}
    </div>

    <p class="note">
    10% of all income is deducted for the Club Fund.
    </p>
</section>

<section>
    <h2 class="title">DIRECT & <span class="blue">MATCHING INCOME</span></h2>

    <div class="grid">
        <div class="card">
            <h3>DIRECT INCOME</h3>
            <h2 class="price">Rs. 100</h2>
            <p>On the Rs. 2,100 joining package.</p>
        </div>

        <div class="card">
            <h3>Rs. 2,100 PACKAGE</h3>
            <h2 class="price">Rs. 200</h2>
            <p>All Pair 1:1</p>
            <p>Capping: Rs. 2,100 Per Day.</p>
        </div>

        <div class="card">
            <h3>Rs. 10,000 PACKAGE</h3>
            <h2 class="price">Rs. 10,000</h2>
            <p>All Pair 1:1</p>
            <p>500 x 20 = Rs. 10,000 Per Day Capping.</p>
        </div>
    </div>
</section>

<section class="dark">
    <h2 class="title">BIG MATCHING <span class="blue">BONUS (16 LEVELS)</span></h2>

    <div class="table-wrap">
    <table>
        <tr>
            <th>S.No</th>
            <th>Level</th>
            <th>Pair</th>
            <th>Income</th>
            <th>Reward</th>
        </tr>

        {% for level,pair,income,reward in big_bonus %}
        <tr>
            <td>{{level}}</td>
            <td>Level - {{'%02d' % level}}</td>
            <td>{{"{:,}".format(pair)}}</td>
            <td>Rs. {{"{:,}".format(income)}}/-</td>
            <td>Rs. {{"{:,}".format(reward)}}/-</td>
        </tr>
        {% endfor %}
    </table>
    </div>

    <h3 class="blue">Total Income: Rs. 36,27,78,000/-</h3>
    <h3 class="blue">Total Reward: Rs. 3,62,77,800/-</h3>
    <p class="note">Approx. 40 Cr combined</p>
</section>

<section>
    <h2 class="title">TRADE MATCHING <span class="blue">BONUS (10 LEVELS)</span></h2>

    <div class="table-wrap">
    <table>
        <tr>
            <th>S.No</th>
            <th>Pair</th>
            <th>Income</th>
            <th>Reward</th>
        </tr>

        {% for pair,income,reward in trade_bonus %}
        <tr>
            <td>{{loop.index}}</td>
            <td>{{"{:,}".format(pair)}} Pair</td>
            <td>Rs. {{"{:,}".format(income)}}/-</td>
            <td>{{reward}}</td>
        </tr>
        {% endfor %}
    </table>
    </div>

    <h3 class="blue">Total Income: Rs. 1,19,65,000/-</h3>
    <h3 class="blue">Total Reward: Rs. 57,68,500/-</h3>
    <p class="note">Approx. 2 Cr combined</p>
</section>

<section class="dark">
    <h2 class="title">AI PROMOTION <span class="blue">INCOME</span></h2>

    <p class="desc">
    Calculated on total profit gained by team members
    through Super Trade Stack purchases:
    </p>

    <div class="grid">
    {% for percentage in [10,5,3,2,1] %}
        <div class="card">
            <h3>LEVEL - {{'%02d' % loop.index}}</h3>
            <h2 class="price">{{percentage}}%</h2>
        </div>
    {% endfor %}
    </div>
</section>

<section>
    <h2 class="title">CLUB <span class="blue">INCOME</span></h2>

    <p class="desc">All Pair 1:1</p>

    <div class="table-wrap">
    <table>
        <tr>
            <th>Club</th>
            <th>Pair Calculation</th>
            <th>Daily Capping</th>
        </tr>

        {% for name,calculation,amount in clubs %}
        <tr>
            <td>{{name}}</td>
            <td>{{calculation}}</td>
            <td>{{amount}} Per Day Capping</td>
        </tr>
        {% endfor %}
    </table>
    </div>

    <p class="note">
    Total income of Rs. 12,60,000/- compulsory for Crown Director.
    </p>
</section>

<section class="dark">
    <h2 class="title">ROYALTY <span class="blue">INCOME</span></h2>

    <p class="desc">Company Turnover - C.T.O</p>

    <div class="table-wrap">
    <table>
        <tr>
            <th>Club</th>
            <th>Royalty</th>
        </tr>

        {% for name,amount in royalties %}
        <tr>
            <td>{{name}}</td>
            <td>{{amount}}</td>
        </tr>
        {% endfor %}
    </table>
    </div>

    <p class="note">
    Recharge package capping compulsory per day.
    </p>
</section>

<!-- CONTACT SECTION: HTML KE ANDAR HI HAI -->

<section id="contact">
    <h2 class="title">CONTACT <span class="blue">US</span></h2>

    <p class="desc">Contact Royal Team for enquiries.</p>

    <div class="grid">

        <div class="card">
            <div class="icon">📞</div>
            <h3>CONTACT NUMBER</h3>
            <p>9335799120</p>
            <a href="tel:9335799120" class="btn">CALL NOW</a>
        </div>

        <div class="card">
            <div class="icon">📘</div>
            <h3>FACEBOOK PAGE</h3>
            <p>Follow Royal Team on Facebook.</p>
            <a href="https://www.facebook.com/share/1CrhSX66Ce/"
               target="_blank" rel="noopener noreferrer"
               class="btn">VISIT FACEBOOK</a>
        </div>

    </div>
</section>

<footer>
    <h2><span>ROYAL TEAM.</span></h2>
    <p>The Sky Is The Limit For Your Success</p>
    <p>Serving new heights to life</p>
    <br>
    <p>© 2026 ROYAL TEAM. All Rights Reserved.</p>
    <p>Income figures and returns are subject to the actual plan terms and applicable conditions.</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        services=SERVICES,
        roadmap=ROADMAP,
        incomes=INCOMES,
        big_bonus=BIG_BONUS,
        trade_bonus=TRADE_BONUS,
        clubs=CLUBS,
        royalties=ROYALTIES
    )

if __name__ == "__main__":
    app.run(debug=True, port=8000)