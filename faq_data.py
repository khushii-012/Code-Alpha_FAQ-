"""
FAQ dataset: Skills in the IT Industry
Each entry has a canonical question and answer.
The chatbot matches user queries against these questions using TF-IDF + cosine similarity.
"""

FAQ_DATA = [
    # ---------- Programming Languages ----------
    {
        "question": "What programming languages should I learn for IT jobs?",
        "answer": "Python, Java, and JavaScript are the most in-demand languages across the industry. Python leads in AI/ML and automation, Java is dominant in enterprise backend systems, and JavaScript is essential for web development. C++ remains valuable for systems and performance-critical roles."
    },
    {
        "question": "Is Python enough to get a job in IT?",
        "answer": "Python alone can get you roles in data science, automation, backend development, and AI/ML, but pairing it with SQL, Git, and a framework (like Django or Flask) makes you far more employable."
    },
    {
        "question": "Should I learn Java or Python first?",
        "answer": "If you're targeting AI/ML, data science, or scripting, start with Python — it has a gentler learning curve. If you want enterprise software development or Android apps, Java is a stronger starting point."
    },
    {
        "question": "Do I need to learn C++ for software engineering jobs?",
        "answer": "Not always. C++ is important for systems programming, game development, and performance-critical applications, but most web, mobile, and data roles don't require it. Python, Java, or JavaScript cover the majority of jobs."
    },
    {
        "question": "What is the difference between frontend and backend development?",
        "answer": "Frontend development focuses on what users see and interact with (HTML, CSS, JavaScript, React/Vue), while backend development handles servers, databases, and business logic (using languages like Python, Java, Node.js) that power the frontend."
    },

    # ---------- Cloud Computing ----------
    {
        "question": "Which cloud platform should I learn AWS Azure or GCP?",
        "answer": "AWS has the largest market share and job demand, making it a safe first choice. Azure is strong in enterprises already using Microsoft products, and GCP is popular for data/ML-heavy roles. Learning one deeply matters more than knowing all three superficially."
    },
    {
        "question": "Is cloud computing skill necessary for all IT jobs?",
        "answer": "Not for every role, but it's increasingly expected for backend, DevOps, data engineering, and infrastructure roles. Even a basic understanding of cloud concepts (compute, storage, networking) is valuable across most IT careers today."
    },
    {
        "question": "What is DevOps and do I need to learn it?",
        "answer": "DevOps is a set of practices that combines software development and IT operations to speed up deployment and improve reliability. It's not mandatory for every role, but skills like CI/CD, Docker, and Kubernetes are highly valued for backend and infrastructure positions."
    },
    {
        "question": "What is the difference between Docker and Kubernetes?",
        "answer": "Docker packages applications into containers so they run consistently across environments. Kubernetes manages and orchestrates many containers at scale — handling deployment, scaling, and recovery automatically. Docker packages, Kubernetes coordinates."
    },

    # ---------- Data Science / AI / ML ----------
    {
        "question": "What skills are needed for a data science career?",
        "answer": "Core skills include Python or R, statistics, SQL, data visualization (Matplotlib/Power BI/Tableau), and machine learning fundamentals. Strong communication skills matter too, since translating data insights for non-technical stakeholders is a big part of the job."
    },
    {
        "question": "Do I need a math background for machine learning?",
        "answer": "A working knowledge of linear algebra, probability, and statistics helps you understand how ML algorithms work, but you don't need to be a math expert to start. Many practitioners learn the necessary math alongside hands-on projects."
    },
    {
        "question": "What is the difference between AI machine learning and deep learning?",
        "answer": "AI is the broad concept of machines simulating human intelligence. Machine learning is a subset of AI where systems learn patterns from data. Deep learning is a subset of ML using neural networks with many layers, especially effective for images, text, and speech."
    },
    {
        "question": "Which libraries should I learn for machine learning?",
        "answer": "Start with NumPy and Pandas for data handling, Scikit-learn for classical ML algorithms, and Matplotlib/Seaborn for visualization. Once comfortable, move to TensorFlow or PyTorch for deep learning."
    },
    {
        "question": "What is NLP in AI?",
        "answer": "NLP, or Natural Language Processing, is the branch of AI focused on enabling computers to understand, interpret, and generate human language — used in chatbots, translation tools, sentiment analysis, and voice assistants."
    },

    # ---------- Cybersecurity ----------
    {
        "question": "What skills are required for a cybersecurity career?",
        "answer": "Key skills include networking fundamentals, understanding of operating systems (Linux especially), knowledge of common vulnerabilities, familiarity with tools like Wireshark and Nmap, and certifications like CompTIA Security+ or CEH for entry-level roles."
    },
    {
        "question": "Is coding required for cybersecurity jobs?",
        "answer": "Not always essential for entry-level roles, but scripting skills in Python or Bash are extremely helpful for automating security tasks, analyzing logs, and understanding how attacks work at a technical level."
    },
    {
        "question": "What certifications help in cybersecurity?",
        "answer": "CompTIA Security+ is a solid entry point, followed by Certified Ethical Hacker (CEH), CISSP for more experienced professionals, and OSCP if you're aiming for penetration testing roles."
    },

    # ---------- Soft Skills & Career ----------
    {
        "question": "What soft skills matter most in the IT industry?",
        "answer": "Communication, problem-solving, adaptability, and teamwork consistently rank as the top soft skills employers look for — especially the ability to explain technical concepts to non-technical stakeholders."
    },
    {
        "question": "How important is Git for a developer?",
        "answer": "Very important. Git and GitHub are used in nearly every professional software team for version control and collaboration. Not knowing Git is often treated as a red flag in interviews, regardless of your programming skill level."
    },
    {
        "question": "Do I need a degree to work in IT?",
        "answer": "A degree helps, especially for larger companies and specific roles, but many IT careers — particularly in web development, QA, and support — are accessible through self-study, bootcamps, certifications, and strong portfolio projects."
    },
    {
        "question": "How do I build a strong portfolio for IT internships?",
        "answer": "Focus on 2-3 well-documented projects that solve a real problem, use a clean GitHub repo with a proper README, and be ready to explain every technical decision behind them — recruiters often probe deeper than the resume bullet points."
    },
    {
        "question": "What should I include on my resume for an IT internship?",
        "answer": "Include specific technologies you've used (not just 'AI-powered' or vague terms), quantified impact where possible, links to GitHub/live projects, and relevant coursework or certifications. Avoid generic buzzwords without backing them up."
    },

    # ---------- Web Development ----------
    {
        "question": "What is full stack development?",
        "answer": "Full stack development means working across both frontend (what users see) and backend (servers, databases, APIs) of an application. A full stack developer can build and connect both layers of a web or mobile app."
    },
    {
        "question": "Which framework should I learn React or Angular?",
        "answer": "React has a larger job market and gentler learning curve, making it a common first choice. Angular is more opinionated and structured, often preferred in large enterprise applications. Vue is a lighter alternative worth knowing too."
    },
    {
        "question": "What is an API and why does it matter?",
        "answer": "An API (Application Programming Interface) lets different software systems communicate with each other. Understanding REST APIs is essential for almost any development role, since most modern applications rely on APIs to connect frontend, backend, and third-party services."
    },
    {
        "question": "What database should I learn SQL or NoSQL?",
        "answer": "Learn SQL first — it's the foundation for relational databases and appears in almost every technical interview. NoSQL databases like MongoDB are worth learning afterward, especially for applications needing flexible or large-scale unstructured data."
    },

    # ---------- Job Roles & Growth ----------
    {
        "question": "What is the difference between a software engineer and a software developer?",
        "answer": "The terms are often used interchangeably, but 'software engineer' sometimes implies a stronger focus on system design, scalability, and engineering principles, while 'developer' can refer more broadly to anyone who writes and maintains code."
    },
    {
        "question": "What does a QA engineer do?",
        "answer": "A QA (Quality Assurance) engineer tests software to find bugs before release, writes test cases, and increasingly automates testing using tools like Selenium or Cypress. It's a strong entry point into the industry for detail-oriented people."
    },
    {
        "question": "How is a business analyst different from a data analyst?",
        "answer": "A business analyst focuses on understanding business needs and translating them into requirements for technical teams, while a data analyst focuses on extracting insights from data using tools like SQL, Excel, and visualization software."
    },
    {
        "question": "What skills does a product manager need in tech?",
        "answer": "Product managers need a mix of business understanding, communication, and enough technical fluency to work closely with engineering teams — they don't usually need to code, but understanding how software gets built is essential."
    },
    {
        "question": "How do I switch careers into IT with no experience?",
        "answer": "Start with one focused path (like web development or data analysis), build 2-3 solid projects, get a relevant certification, and consider internships or freelance work to build real experience — most successful switchers focus on depth over breadth early on."
    },

    # ---------- Interview Prep ----------
    {
        "question": "How do I prepare for a technical interview?",
        "answer": "Practice data structures and algorithms on platforms like LeetCode, be ready to explain your past projects in depth (not just what they do, but why you made specific technical choices), and practice explaining your thought process out loud."
    },
    {
        "question": "What are data structures and algorithms and why do interviews test them?",
        "answer": "Data structures (arrays, linked lists, trees, graphs) and algorithms (sorting, searching, recursion) are the building blocks of efficient code. Interviews test them because they reveal how you think about problem-solving and performance, not just whether you can code."
    },
    {
        "question": "What is system design and why does it matter for interviews?",
        "answer": "System design is about architecting large-scale applications — covering databases, caching, load balancing, and scalability. It's usually tested in interviews for mid-to-senior roles to assess how you'd build software that handles real-world scale."
    },
]