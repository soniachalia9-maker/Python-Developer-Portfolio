<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Portfolio | Beginner Developer</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        /* Reset and Base Styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #2c3e50, #4a6491);
            color: #333;
            line-height: 1.6;
            min-height: 100vh;
        }

        /* Container */
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        /* Header */
        .header {
            text-align: center;
            padding: 40px 0;
            color: white;
        }

        .python-logo {
            font-size: 60px;
            color: #FFD43B;
            margin-bottom: 20px;
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .header h1 {
            font-size: 2.8rem;
            margin-bottom: 10px;
            background: linear-gradient(45deg, #FFD43B, #4584b6);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }

        .header p {
            font-size: 1.2rem;
            opacity: 0.9;
            max-width: 600px;
            margin: 0 auto;
        }

        /* Navigation */
        .nav {
            background: #1e2a3a;
            border-radius: 10px;
            padding: 15px;
            margin: 20px 0;
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }

        .nav-btn {
            background: #4584b6;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            transition: all 0.3s;
        }

        .nav-btn:hover, .nav-btn.active {
            background: #FFD43B;
            color: #2c3e50;
            transform: translateY(-2px);
        }

        /* Main Content */
        .content {
            display: grid;
            grid-template-columns: 1fr;
            gap: 30px;
        }

        @media (min-width: 768px) {
            .content {
                grid-template-columns: 1fr 1fr;
            }
        }

        /* Cards */
        .card {
            background: white;
            border-radius: 10px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }

        .card:hover {
            transform: translateY(-5px);
        }

        .card h2 {
            color: #4584b6;
            margin-bottom: 15px;
            font-size: 1.5rem;
        }

        .card h3 {
            color: #2c3e50;
            margin-bottom: 10px;
            font-size: 1.2rem;
        }

        /* Python Code Display */
        .code-block {
            background: #2c3e50;
            color: #f8f8f2;
            border-radius: 5px;
            padding: 20px;
            margin: 15px 0;
            overflow-x: auto;
            font-family: 'Courier New', monospace;
            font-size: 14px;
        }

        .code-line {
            margin: 5px 0;
            padding-left: 10px;
            border-left: 3px solid #FFD43B;
        }

        .keyword { color: #ff6b6b; }
        .function { color: #61afef; }
        .string { color: #98c379; }
        .comment { color: #7f8c8d; }
        .number { color: #d19a66; }

        /* Progress Bars */
        .progress-container {
            margin: 15px 0;
        }

        .skill-name {
            display: flex;
            justify-content: space-between;
            margin-bottom: 5px;
        }

        .progress-bar {
            height: 10px;
            background: #ecf0f1;
            border-radius: 5px;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #FFD43B, #4584b6);
            border-radius: 5px;
            transition: width 1.5s ease-in-out;
        }

        /* Projects Grid */
        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 15px;
        }

        .project-card {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 15px;
            border: 2px solid #4584b6;
        }

        .project-card h4 {
            color: #2c3e50;
            margin-bottom: 10px;
        }

        .project-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 5px;
            margin-top: 10px;
        }

        .tag {
            background: #FFD43B;
            color: #2c3e50;
            padding: 3px 8px;
            border-radius: 3px;
            font-size: 12px;
        }

        /* Contact Form */
        .contact-form {
            display: flex;
            flex-direction: column;
            gap: 15px;
        }

        .form-group {
            display: flex;
            flex-direction: column;
        }

        .form-group label {
            margin-bottom: 5px;
            color: #2c3e50;
            font-weight: 600;
        }

        .form-control {
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
        }

        .form-control:focus {
            outline: none;
            border-color: #4584b6;
        }

        .submit-btn {
            background: #4584b6;
            color: white;
            border: none;
            padding: 12px;
            border-radius: 5px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s;
        }

        .submit-btn:hover {
            background: #FFD43B;
            color: #2c3e50;
        }

        /* Social Links */
        .social-links {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-top: 30px;
            padding: 20px;
        }

        .social-icon {
            font-size: 24px;
            color: white;
            transition: transform 0.3s;
        }

        .social-icon:hover {
            transform: scale(1.2);
            color: #FFD43B;
        }

        /* Footer */
        .footer {
            text-align: center;
            color: white;
            padding: 20px;
            margin-top: 40px;
            opacity: 0.8;
        }

        /* Responsive Design */
        @media (max-width: 768px) {
            .header h1 {
                font-size: 2rem;
            }
            
            .nav {
                flex-direction: column;
                align-items: center;
            }
            
            .nav-btn {
                width: 80%;
            }
        }

        /* Print Button */
        .print-btn {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: #FFD43B;
            color: #2c3e50;
            border: none;
            padding: 10px 15px;
            border-radius: 50%;
            cursor: pointer;
            font-size: 18px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.2);
            z-index: 100;
        }
    </style>
</head>
<body>
    <!-- Print Button -->
    <button class="print-btn" onclick="window.print()">
        <i class="fas fa-print"></i>
    </button>

    <!-- Header -->
    <div class="header">
        <div class="python-logo">
            <i class="fab fa-python"></i>
        </div>
        <h1>Python Developer Portfolio</h1>
        <p>Beginner Python Developer | Passionate about Coding & Problem Solving</p>
    </div>

    <div class="container">
        <!-- Navigation -->
        <div class="nav">
            <button class="nav-btn active" data-target="about">About Me</button>
            <button class="nav-btn" data-target="skills">Python Skills</button>
            <button class="nav-btn" data-target="projects">Projects</button>
            <button class="nav-btn" data-target="code">Code Examples</button>
            <button class="nav-btn" data-target="contact">Contact</button>
        </div>

        <!-- Main Content -->
        <div class="content">
            <!-- About Me Card -->
            <div class="card active-section" id="about">
                <h2><i class="fas fa-user"></i> About Me</h2>
                <p>Hi! I'm a passionate Python beginner on an exciting coding journey. I love solving problems and building things with code.</p>
                
                <div class="code-block">
                    <div class="code-line"><span class="comment"># My Python Journey</span></div>
                    <div class="code-line"><span class="keyword">name</span> = <span class="string">"Python Learner"</span></div>
                    <div class="code-line"><span class="keyword">experience</span> = <span class="number">6</span> <span class="comment"># months</span></div>
                    <div class="code-line"><span class="keyword">passion</span> = <span class="string">"Learning & Building"</span></div>
                    <div class="code-line"><span class="keyword">goal</span> = <span class="string">"Become a Professional Developer"</span></div>
                </div>

                <h3>Currently Learning:</h3>
                <ul style="margin-left: 20px; margin-top: 10px;">
                    <li>Python Basics & Advanced Concepts</li>
                    <li>Web Development with Flask</li>
                    <li>Data Analysis with Pandas</li>
                    <li>Automation Scripts</li>
                </ul>
            </div>

            <!-- Skills Card -->
            <div class="card" id="skills" style="display: none;">
                <h2><i class="fas fa-code"></i> Python Skills</h2>
                
                <div class="progress-container">
                    <div class="skill-name">
                        <span>Python Basics</span>
                        <span>90%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" data-width="90"></div>
                    </div>
                </div>

                <div class="progress-container">
                    <div class="skill-name">
                        <span>Web Scraping</span>
                        <span>75%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" data-width="75"></div>
                    </div>
                </div>

                <div class="progress-container">
                    <div class="skill-name">
                        <span>Data Analysis</span>
                        <span>70%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" data-width="70"></div>
                    </div>
                </div>

                <div class="progress-container">
                    <div class="skill-name">
                        <span>Automation</span>
                        <span>85%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" data-width="85"></div>
                    </div>
                </div>

                <h3 style="margin-top: 20px;">Libraries I Use:</h3>
                <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px;">
                    <span class="tag">NumPy</span>
                    <span class="tag">Pandas</span>
                    <span class="tag">Matplotlib</span>
                    <span class="tag">BeautifulSoup</span>
                    <span class="tag">Selenium</span>
                    <span class="tag">Flask</span>
                    <span class="tag">Requests</span>
                </div>
            </div>

            <!-- Projects Card -->
            <div class="card" id="projects" style="display: none;">
                <h2><i class="fas fa-project-diagram"></i> Python Projects</h2>
                <p>Here are some projects I've built while learning Python:</p>
                
                <div class="projects-grid">
                    <div class="project-card">
                        <h4>Weather App</h4>
                        <p>Fetches real-time weather data using API</p>
                        <div class="project-tags">
                            <span class="tag">Requests</span>
                            <span class="tag">API</span>
                            <span class="tag">JSON</span>
                        </div>
                    </div>
                    
                    <div class="project-card">
                        <h4>Expense Tracker</h4>
                        <p>Tracks daily expenses with data visualization</p>
                        <div class="project-tags">
                            <span class="tag">Pandas</span>
                            <span class="tag">Matplotlib</span>
                            <span class="tag">CSV</span>
                        </div>
                    </div>
                    
                    <div class="project-card">
                        <h4>Web Scraper</h4>
                        <p>Extracts data from websites automatically</p>
                        <div class="project-tags">
                            <span class="tag">BeautifulSoup</span>
                            <span class="tag">Selenium</span>
                        </div>
                    </div>
                    
                    <div class="project-card">
                        <h4>To-Do List App</h4>
                        <p>GUI application for task management</p>
                        <div class="project-tags">
                            <span class="tag">Tkinter</span>
                            <span class="tag">GUI</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Code Examples Card -->
            <div class="card" id="code" style="display: none;">
                <h2><i class="fas fa-file-code"></i> Python Code Examples</h2>
                
                <h3>Example 1: Calculator Function</h3>
                <div class="code-block">
                    <div class="code-line"><span class="keyword">def</span> <span class="function">calculator</span>(num1, num2, operation):</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">if</span> operation == <span class="string">"add"</span>:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> num1 + num2</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">elif</span> operation == <span class="string">"subtract"</span>:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> num1 - num2</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">elif</span> operation == <span class="string">"multiply"</span>:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> num1 * num2</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">elif</span> operation == <span class="string">"divide"</span>:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> num1 / num2 <span class="keyword">if</span> num2 != <span class="number">0</span> <span class="keyword">else</span> <span class="string">"Error: Division by zero"</span></div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">else</span>:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> <span class="string">"Invalid operation"</span></div>
                </div>

                <h3 style="margin-top: 20px;">Example 2: Web Scraper</h3>
                <div class="code-block">
                    <div class="code-line"><span class="keyword">import</span> requests</div>
                    <div class="code-line"><span class="keyword">from</span> bs4 <span class="keyword">import</span> BeautifulSoup</div>
                    <div class="code-line"><br></div>
                    <div class="code-line"><span class="keyword">def</span> <span class="function">get_headlines</span>(url):</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;response = requests.get(url)</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;soup = BeautifulSoup(response.text, <span class="string">'html.parser'</span>)</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;headlines = []</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">for</span> headline <span class="keyword">in</span> soup.find_all(<span class="string">'h2'</span>)[:5]:</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;headlines.append(headline.text.strip())</div>
                    <div class="code-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> headlines</div>
                </div>
            </div>

            <!-- Contact Card -->
            <div class="card" id="contact" style="display: none;">
                <h2><i class="fas fa-envelope"></i> Contact Me</h2>
                <p>Let's connect and talk about Python!</p>
                
                <form class="contact-form" id="contactForm">
                    <div class="form-group">
                        <label for="name">Your Name</label>
                        <input type="text" id="name" class="form-control" placeholder="Enter your name" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="email">Email Address</label>
                        <input type="email" id="email" class="form-control" placeholder="Enter your email" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="message">Message</label>
                        <textarea id="message" class="form-control" rows="4" placeholder="Your message here..." required></textarea>
                    </div>
                    
                    <button type="submit" class="submit-btn">Send Message</button>
                </form>
                
                <div style="margin-top: 30px; text-align: center;">
                    <h3>Connect with me on:</h3>
                    <div class="social-links">
                        <a href="#" class="social-icon"><i class="fab fa-linkedin"></i></a>
                        <a href="#" class="social-icon"><i class="fab fa-github"></i></a>
                        <a href="#" class="social-icon"><i class="fab fa-twitter"></i></a>
                        <a href="#" class="social-icon"><i class="fab fa-codepen"></i></a>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <div class="footer">
        <p>Made with <i class="fas fa-heart" style="color:#ff6b6b;"></i> and Python</p>
        <p>© 2024 Python Developer Portfolio | Beginner Level</p>
    </div>

    <script>
        // Navigation functionality
        document.querySelectorAll('.nav-btn').forEach(button => {
            button.addEventListener('click', () => {
                // Remove active class from all buttons
                document.querySelectorAll('.nav-btn').forEach(btn => {
                    btn.classList.remove('active');
                });
                
                // Add active class to clicked button
                button.classList.add('active');
                
                // Hide all sections
                document.querySelectorAll('.card').forEach(section => {
                    section.style.display = 'none';
                });
                
                // Show target section
                const targetId = button.getAttribute('data-target');
                document.getElementById(targetId).style.display = 'block';
            });
        });

        // Animate progress bars when skills section is shown
        document.querySelector('[data-target="skills"]').addEventListener('click', () => {
            setTimeout(() => {
                document.querySelectorAll('.progress-fill').forEach(bar => {
                    const width = bar.getAttribute('data-width');
                    bar.style.width = width + '%';
                });
            }, 100);
        });

        // Contact form submission
        document.getElementById('contactForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Get form values
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;
            const message = document.getElementById('message').value;
            
            // Simple validation
            if(name && email && message) {
                // In a real application, you would send this data to a server
                alert(`Thank you ${name}! Your message has been received.\n\nThis is a demo. In a real website, this would send an email to me.`);
                
                // Reset form
                this.reset();
                
                // Show a cute Python message
                console.log("%c🐍 Python says: Message received from " + name, "color: #FFD43B; font-size: 14px;");
            }
        });

        // Add some interactive Python examples
        document.querySelector('[data-target="code"]').addEventListener('click', () => {
            // Add a fun console message
            setTimeout(() => {
                console.log("%c🧪 Try running this Python code in your terminal:", "color: #4584b6; font-size: 14px;");
                console.log("%cprint('Hello from Python Portfolio!')", "color: #98c379; font-size: 14px; font-family: monospace;");
            }, 500);
        });

        // Add a fun hover effect to Python logo
        const pythonLogo = document.querySelector('.python-logo');
        pythonLogo.addEventListener('mouseenter', () => {
            pythonLogo.style.transform = 'scale(1.1)';
            pythonLogo.style.transition = 'transform 0.3s';
        });
        
        pythonLogo.addEventListener('mouseleave', () => {
            pythonLogo.style.transform = 'scale(1)';
        });

        // Auto-type effect for the header
        const headerText = "Beginner Python Developer | Passionate about Coding & Problem Solving";
        let i = 0;
        const typingElement = document.querySelector('.header p');
        
        function typeWriter() {
            if (i < headerText.length) {
                typingElement.textContent += headerText.charAt(i);
                i++;
                setTimeout(typeWriter, 50);
            }
        }
        
        // Start typing effect after page loads
        window.addEventListener('load', () => {
            typingElement.textContent = '';
            typeWriter();
        });

        // Add a fun easter egg
        document.addEventListener('keypress', (e) => {
            if(e.key === 'p' && e.ctrlKey) {
                alert("🐍 Python Power! You found the secret key!");
            }
        });

        // Initialize first section
        document.querySelector('.nav-btn.active').click();
    </script>
</body>
</html>