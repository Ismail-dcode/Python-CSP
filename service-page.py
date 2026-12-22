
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
<title>Ismail Shaikh | Cloud & DevOps Services</title>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: #090d18;
    color: #f8fafc;
    font-family: 'Inter', sans-serif;
}

nav {
    padding: 25px 9%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #1e293b;
}

.logo {
    font-size: 22px;
    font-weight: 800;
}

.logo span {
    color: #818cf8;
}

nav a {
    color: #cbd5e1;
    text-decoration: none;
    margin-left: 25px;
    font-size: 14px;
}

.hero {
    text-align: center;
    padding: 110px 20px 85px;
    background: radial-gradient(circle at 50% 0%, #25265a 0%, #090d18 65%);
}

.tag {
    display: inline-block;
    color: #a5b4fc;
    border: 1px solid #373b75;
    background: #1e1b4b66;
    padding: 9px 18px;
    border-radius: 30px;
    font-size: 12px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: clamp(38px, 6vw, 65px);
    max-width: 850px;
    margin: auto;
    line-height: 1.15;
    letter-spacing: -2px;
}

.hero h1 span {
    color: #818cf8;
}

.hero p {
    color: #94a3b8;
    max-width: 650px;
    margin: 25px auto 30px;
    line-height: 1.8;
    font-size: 16px;
}

.btn {
    display: inline-block;
    background: #6366f1;
    color: white;
    text-decoration: none;
    padding: 14px 25px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 600;
    transition: .3s;
}

.btn:hover {
    background: #4f46e5;
    transform: translateY(-3px);
}

.section {
    padding: 80px 9%;
}

.heading {
    text-align: center;
    margin-bottom: 50px;
}

.heading small {
    color: #818cf8;
    text-transform: uppercase;
    letter-spacing: 3px;
    font-weight: 700;
}

.heading h2 {
    font-size: 34px;
    margin-top: 15px;
}

.heading p {
    color: #94a3b8;
    margin-top: 15px;
    line-height: 1.7;
}

.services {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
}

.card {
    background: #111827;
    border: 1px solid #263249;
    border-radius: 14px;
    padding: 30px;
    transition: .3s;
}

.card:hover {
    border-color: #6366f1;
    transform: translateY(-7px);
    background: #151d30;
}

.icon {
    width: 55px;
    height: 55px;
    display: grid;
    place-items: center;
    background: #312e81;
    border-radius: 12px;
    font-size: 25px;
    margin-bottom: 25px;
}

.card h3 {
    font-size: 19px;
    margin-bottom: 15px;
}

.card p {
    color: #94a3b8;
    line-height: 1.8;
    font-size: 14px;
    min-height: 75px;
}

.card a {
    display: inline-block;
    margin-top: 22px;
    color: #a5b4fc;
    text-decoration: none;
    font-size: 13px;
    font-weight: 600;
}

.stack {
    background: #111827;
    border-top: 1px solid #263249;
    border-bottom: 1px solid #263249;
}

.tech {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 35px;
}

.tech span {
    padding: 13px 22px;
    border: 1px solid #334155;
    border-radius: 8px;
    color: #cbd5e1;
    background: #172033;
    font-size: 14px;
}

.about {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 50px;
    align-items: center;
}

.about h2 {
    font-size: 35px;
    margin-bottom: 20px;
}

.about p {
    color: #94a3b8;
    line-height: 1.9;
    margin-bottom: 20px;
}

.about-box {
    padding: 35px;
    background: linear-gradient(145deg, #1e1b4b, #111827);
    border: 1px solid #373b75;
    border-radius: 15px;
}

.about-box h3 {
    color: #a5b4fc;
    margin-bottom: 20px;
}

.about-box li {
    list-style: none;
    padding: 12px 0;
    color: #cbd5e1;
    border-bottom: 1px solid #334155;
    font-size: 14px;
}

.contact {
    text-align: center;
    padding: 85px 20px;
    background: linear-gradient(135deg, #1e1b4b, #111827);
}

.contact h2 {
    font-size: 36px;
    margin-bottom: 20px;
}

.contact p {
    color: #a5b4fc;
    margin-bottom: 30px;
    line-height: 1.8;
}

footer {
    padding: 30px 9%;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 20px;
    color: #64748b;
    font-size: 13px;
}

footer a {
    color: #a5b4fc;
    text-decoration: none;
}

@media(max-width: 850px) {
    .services {
        grid-template-columns: repeat(2, 1fr);
    }

    .about {
        grid-template-columns: 1fr;
    }
}

@media(max-width: 550px) {
    nav {
        padding: 20px;
    }

    nav a {
        margin-left: 10px;
        font-size: 12px;
    }

    .services {
        grid-template-columns: 1fr;
    }

    .section {
        padding: 60px 6%;
    }

    .hero h1 {
        letter-spacing: -1px;
    }

    .heading h2, .contact h2 {
        font-size: 27px;
    }
}
</style>
</head>

<body>

<nav>
    <div class="logo">Ismail<span>.</span></div>
    <div>
        <a href="#services">Services</a>
        <a href="#about">About</a>
        <a href="#contact">Contact</a>
    </div>
</nav>

<section class="hero">
    <div class="tag">CLOUD • LINUX • DEVOPS</div>

    <h1>
        Building Reliable
        <span>Cloud Infrastructure</span>
        & Deployment Solutions.
    </h1>

    <p>
        Helping businesses and developers deploy applications,
        manage infrastructure and automate workflows using
        modern cloud and DevOps technologies.
    </p>

    <a href="#services" class="btn">Explore My Services →</a>
</section>

<section class="section" id="services">

    <div class="heading">
        <small>WHAT I OFFER</small>
        <h2>My Services</h2>
        <p>Infrastructure, automation and cloud solutions
        to support reliable application delivery.</p>
    </div>

    <div class="services">

        <div class="card">
            <div class="icon">☁️</div>
            <h3>AWS Cloud Infrastructure</h3>
            <p>
                Cloud infrastructure setup and configuration
                using AWS services, including EC2, S3, IAM,
                VPC and CloudFront.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

        <div class="card">
            <div class="icon">🐧</div>
            <h3>Linux Administration</h3>
            <p>
                Linux server configuration, user management,
                permissions, storage management, services
                and system administration.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

        <div class="card">
            <div class="icon">🐳</div>
            <h3>Docker & Containerization</h3>
            <p>
                Containerize applications, create Dockerfiles,
                manage images and configure container-based
                application environments.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

        <div class="card">
            <div class="icon">⚙️</div>
            <h3>CI/CD Automation</h3>
            <p>
                Automate build and deployment workflows
                using GitHub Actions, Docker and
                continuous integration pipelines.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

        <div class="card">
            <div class="icon">🚀</div>
            <h3>Application Deployment</h3>
            <p>
                Deploy web applications on cloud servers,
                configure environments and manage
                application deployment workflows.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

        <div class="card">
            <div class="icon">🔗</div>
            <h3>Git & GitHub Workflows</h3>
            <p>
                Repository setup, version control,
                collaboration workflows, branching
                strategies and deployment integration.
            </p>
            <a href="#contact">Discuss a project →</a>
        </div>

    </div>
</section>

<section class="section stack">
    <div class="heading">
        <small>MY TOOLKIT</small>
        <h2>Technologies I Work With</h2>
        <p>Tools and platforms used across my cloud projects.</p>
    </div>

    <div class="tech">
        <span>AWS</span>
        <span>Linux</span>
        <span>Docker</span>
        <span>Git</span>
        <span>GitHub</span>
        <span>GitHub Actions</span>
        <span>Bash</span>
        <span>Networking</span>
        <span>CI/CD</span>
        <span>Amazon EC2</span>
        <span>Amazon S3</span>
        <span>IAM</span>
        <span>CloudFront</span>
    </div>
</section>

<section class="section" id="about">
    <div class="about">

        <div>
            <small style="color:#818cf8;letter-spacing:3px">
                ABOUT ME
            </small>

            <h2>Turning Infrastructure Into Reliable Solutions.</h2>

            <p>
                I'm Ismail Shaikh, a Computer Science student
                focused on Cloud Computing, Linux and DevOps.
                I enjoy working with infrastructure, automating
                workflows and deploying applications.
            </p>

            <p>
                My approach focuses on practical implementation,
                reliable configurations and continuously
                improving deployment processes.
            </p>

            <a href="https://ismailshaikh.in"
               class="btn" target="_blank">
               Visit My Portfolio →
            </a>
        </div>

        <div class="about-box">
            <h3>My Professional Focus</h3>
            <ul>
                <li>✓ AWS Cloud Architecture</li>
                <li>✓ Linux System Administration</li>
                <li>✓ Containerization & Docker</li>
                <li>✓ CI/CD Pipeline Automation</li>
                <li>✓ Cloud Application Deployment</li>
                <li>✓ Infrastructure Management</li>
            </ul>
        </div>

    </div>
</section>

<section class="contact" id="contact">
    <h2>Have a Project in Mind?</h2>

    <p>
        Let's discuss how cloud infrastructure,
        automation and deployment solutions can
        help bring your project to life.
    </p>

    <a href="mailto:contact@ismailshaikh.in" class="btn">
        Get In Touch →
    </a>
</section>

<footer>
    <div>© 2026 Ismail Shaikh. All rights reserved.</div>

    <div>
        <a href="https://ismailshaikh.in">Portfolio</a> &nbsp; | &nbsp;
        <a href="https://github.com/Ismail-dcode">GitHub</a> &nbsp; | &nbsp;
        <a href="https://linkedin.com">LinkedIn</a>
    </div>
</footer>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)
