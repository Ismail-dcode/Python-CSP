
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():

    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FreelanceHub | Find Your Talent</title>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Inter', sans-serif;
    background: #f8fafc;
    color: #172033;
}

nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 22px 8%;
    background: white;
    border-bottom: 1px solid #e5e7eb;
}

.logo {
    font-size: 25px;
    font-weight: 800;
    color: #635bff;
}

.nav-links {
    display: flex;
    gap: 30px;
    align-items: center;
}

.nav-links a {
    text-decoration: none;
    color: #475569;
    font-size: 14px;
    font-weight: 600;
}

.btn {
    background: #635bff;
    color: white;
    padding: 12px 22px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: 600;
    border: none;
}

.hero {
    padding: 95px 8%;
    text-align: center;
    background: linear-gradient(135deg, #eef2ff, #f8fafc);
}

.hero h1 {
    font-size: clamp(38px, 5vw, 65px);
    max-width: 850px;
    margin: auto;
    line-height: 1.15;
}

.hero h1 span {
    color: #635bff;
}

.hero p {
    margin: 25px auto;
    color: #64748b;
    font-size: 17px;
    max-width: 600px;
    line-height: 1.7;
}

.search-box {
    background: white;
    padding: 10px;
    border-radius: 12px;
    display: flex;
    max-width: 650px;
    margin: 35px auto;
    box-shadow: 0 10px 30px #0000000d;
}

.search-box input {
    flex: 1;
    border: none;
    outline: none;
    padding: 15px;
    font-size: 15px;
}

.section {
    padding: 75px 8%;
}

.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 35px;
}

.section-header h2 {
    font-size: 30px;
}

.section-header a {
    color: #635bff;
    text-decoration: none;
    font-weight: 600;
}

.categories {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
}

.category {
    background: white;
    padding: 30px 20px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    transition: .3s;
}

.category:hover, .freelancer:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px #0000000d;
}

.category .icon {
    font-size: 32px;
    margin-bottom: 18px;
}

.category h3 {
    margin-bottom: 8px;
}

.category p {
    color: #94a3b8;
    font-size: 13px;
}

.freelancers {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
}

.freelancer {
    background: white;
    border-radius: 15px;
    overflow: hidden;
    border: 1px solid #e5e7eb;
    transition: .3s;
}

.freelancer img {
    width: 100%;
    height: 210px;
    object-fit: cover;
}

.freelancer-content {
    padding: 22px;
}

.freelancer-content h3 {
    margin-bottom: 8px;
}

.freelancer-content p {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 15px;
}

.rating {
    color: #f59e0b;
    font-weight: 700;
    margin-bottom: 15px;
}

.price {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid #e5e7eb;
    padding-top: 15px;
}

.price strong {
    font-size: 19px;
}

.projects {
    background: #eef2ff;
}

.project-list {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
}

.project {
    background: white;
    padding: 25px;
    border-radius: 12px;
}

.project h3 {
    margin-bottom: 12px;
}

.project p {
    color: #64748b;
    font-size: 14px;
    line-height: 1.6;
}

.tags {
    display: flex;
    gap: 8px;
    margin: 18px 0;
    flex-wrap: wrap;
}

.tags span {
    background: #eef2ff;
    color: #635bff;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 12px;
}

.testimonials {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.review {
    background: white;
    padding: 28px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
}

.review p {
    color: #64748b;
    line-height: 1.7;
    margin-bottom: 20px;
}

.cta {
    margin: 40px 8%;
    background: #635bff;
    color: white;
    text-align: center;
    padding: 65px 20px;
    border-radius: 20px;
}

.cta h2 {
    font-size: 35px;
    margin-bottom: 15px;
}

.cta p {
    margin-bottom: 25px;
    color: #e0e7ff;
}

.cta a {
    background: white;
    color: #635bff;
    padding: 14px 25px;
    text-decoration: none;
    border-radius: 8px;
    font-weight: 700;
}

footer {
    background: #111827;
    color: white;
    padding: 55px 8%;
    display: flex;
    justify-content: space-between;
    gap: 30px;
    flex-wrap: wrap;
}

footer p {
    color: #94a3b8;
    margin-top: 15px;
    font-size: 14px;
}

footer a {
    display: block;
    color: #cbd5e1;
    text-decoration: none;
    margin-top: 12px;
    font-size: 14px;
}

@media(max-width: 850px) {
    .categories { grid-template-columns: repeat(2, 1fr); }
    .freelancers, .testimonials { grid-template-columns: 1fr 1fr; }
}

@media(max-width: 600px) {
    nav { padding: 20px; }
    .nav-links a:not(.btn) { display: none; }
    .section { padding: 55px 6%; }
    .categories, .freelancers, .project-list,
    .testimonials { grid-template-columns: 1fr; }
    .hero { padding: 70px 6%; }
    .search-box { flex-direction: column; gap: 10px; }
    .section-header h2 { font-size: 23px; }
}
</style>
</head>

<body>

<nav>
    <div class="logo">FreelanceHub.</div>
    <div class="nav-links">
        <a href="#categories">Categories</a>
        <a href="#freelancers">Freelancers</a>
        <a href="#projects">Projects</a>
        <a href="#login">Login</a>
        <a href="#join" class="btn">Join Now</a>
    </div>
</nav>

<section class="hero">
    <h1>Find the right talent for <span>your next big idea.</span></h1>
    <p>
        Connect with talented freelancers around the world.
        Find experts, collaborate on projects and bring your ideas to life.
    </p>

    <div class="search-box">
        <input type="text" placeholder="What service are you looking for?">
        <a href="#freelancers" class="btn">Explore Talent</a>
    </div>

    <p>Popular: Web Development · UI/UX Design · Marketing · Writing</p>
</section>

<section class="section" id="categories">
    <div class="section-header">
        <h2>Explore Categories</h2>
        <a href="#freelancers">View All →</a>
    </div>

    <div class="categories">
        <div class="category">
            <div class="icon">💻</div>
            <h3>Development</h3>
            <p>1,200+ freelancers</p>
        </div>

        <div class="category">
            <div class="icon">🎨</div>
            <h3>Design & Creative</h3>
            <p>850+ freelancers</p>
        </div>

        <div class="category">
            <div class="icon">📈</div>
            <h3>Digital Marketing</h3>
            <p>600+ freelancers</p>
        </div>

        <div class="category">
            <div class="icon">✍️</div>
            <h3>Writing</h3>
            <p>400+ freelancers</p>
        </div>
    </div>
</section>

<section class="section" id="freelancers">
    <div class="section-header">
        <h2>Featured Freelancers</h2>
        <a href="#join">Become a Freelancer →</a>
    </div>

    <div class="freelancers">

        <div class="freelancer">
            <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=600" alt="Freelancer">
            <div class="freelancer-content">
                <h3>Alex Morgan</h3>
                <p>Full Stack Developer</p>
                <div class="rating">★ 4.9 (120 Reviews)</div>
                <div class="price">
                    <strong>$45/hr</strong>
                    <a href="#join">View Profile →</a>
                </div>
            </div>
        </div>

        <div class="freelancer">
            <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=600" alt="Freelancer">
            <div class="freelancer-content">
                <h3>Sarah Williams</h3>
                <p>UI/UX Designer</p>
                <div class="rating">★ 5.0 (98 Reviews)</div>
                <div class="price">
                    <strong>$35/hr</strong>
                    <a href="#join">View Profile →</a>
                </div>
            </div>
        </div>

        <div class="freelancer">
            <img src="https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=600" alt="Freelancer">
            <div class="freelancer-content">
                <h3>David Wilson</h3>
                <p>Cloud Engineer</p>
                <div class="rating">★ 4.8 (85 Reviews)</div>
                <div class="price">
                    <strong>$55/hr</strong>
                    <a href="#join">View Profile →</a>
                </div>
            </div>
        </div>

    </div>
</section>

<section class="section projects" id="projects">
    <div class="section-header">
        <h2>Latest Projects</h2>
        <a href="#join">Post a Project →</a>
    </div>

    <div class="project-list">

        <div class="project">
            <h3>Build a Modern E-commerce Website</h3>
            <p>Looking for an experienced developer to build a responsive online shopping platform.</p>
            <div class="tags">
                <span>React</span>
                <span>Node.js</span>
                <span>MongoDB</span>
            </div>
            <strong>Budget: $500 - $1,000</strong>
        </div>

        <div class="project">
            <h3>Design a SaaS Dashboard</h3>
            <p>Need a creative designer to create a clean and modern SaaS dashboard interface.</p>
            <div class="tags">
                <span>Figma</span>
                <span>UI/UX</span>
                <span>Dashboard</span>
            </div>
            <strong>Budget: $300 - $600</strong>
        </div>

        <div class="project">
            <h3>AWS Infrastructure Setup</h3>
            <p>Looking for an AWS expert to configure scalable cloud infrastructure.</p>
            <div class="tags">
                <span>AWS</span>
                <span>Docker</span>
                <span>DevOps</span>
            </div>
            <strong>Budget: $400 - $800</strong>
        </div>

        <div class="project">
            <h3>SEO and Content Strategy</h3>
            <p>Need a specialist to improve website ranking and organic traffic.</p>
            <div class="tags">
                <span>SEO</span>
                <span>Content</span>
                <span>Marketing</span>
            </div>
            <strong>Budget: $200 - $400</strong>
        </div>

    </div>
</section>

<section class="section">
    <div class="section-header">
        <h2>What People Say</h2>
    </div>

    <div class="testimonials">
        <div class="review">
            <div class="rating">★★★★★</div>
            <p>"Found an amazing developer who transformed our business idea into reality."</p>
            <strong>Michael Brown</strong>
        </div>

        <div class="review">
            <div class="rating">★★★★★</div>
            <p>"The platform made finding the right designer incredibly easy."</p>
            <strong>Emily Davis</strong>
        </div>

        <div class="review">
            <div class="rating">★★★★★</div>
            <p>"A great place to discover opportunities and work with global clients."</p>
            <strong>James Anderson</strong>
        </div>
    </div>
</section>

<section class="cta" id="join">
    <h2>Ready to start something great?</h2>
    <p>Join our growing community of talented professionals.</p>
    <a href="#categories">Get Started Today →</a>
</section>

<footer>
    <div>
        <h2>FreelanceHub.</h2>
        <p>Connecting talent with opportunity.</p>
    </div>

    <div>
        <h3>Explore</h3>
        <a href="#categories">Categories</a>
        <a href="#freelancers">Freelancers</a>
        <a href="#projects">Projects</a>
    </div>

    <div>
        <h3>Company</h3>
        <a href="#join">About Us</a>
        <a href="#join">Contact</a>
        <a href="#join">Privacy Policy</a>
    </div>

    <div>
        <h3>Community</h3>
        <a href="#join">Become a Freelancer</a>
        <a href="#join">Find Work</a>
        <a href="#join">Help Center</a>
    </div>
</footer>

</body>
</html>
    """)


if __name__ == "__main__":
    app.run(debug=True)
""")

</head>
<body>
</body>
</html>
    """


if __name__ == "__main__":
    app.run(debug=True)
