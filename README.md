Career Connect – AI-Assisted Job & Internship Portal

Career Connect is a Django-based web application designed to connect job seekers with recruiters through a centralized platform for job discovery, applications, and career guidance.

The platform combines traditional job portal functionality with AI-assisted career recommendations and resume-based skill matching to help candidates identify relevant opportunities and understand their skill gaps.

Key Features

1. User Authentication & Role Management

- User registration and login.
- Separate roles for Job Seekers and Recruiters.
- Role-based access to platform features.

2. Job & Internship Management

- Recruiters can create, update, and delete job and internship listings.
- Job seekers can browse available opportunities.
- Search and filter opportunities based on relevant criteria.

3. Job Seeker Profiles

- Create and manage professional profiles.
- Upload and view resumes in PDF format.
- Add projects and professional information.

4. Resume Skill Matching

- Extract skills from uploaded PDF resumes.
- Compare candidate skills with job requirements.
- Display matched skills and missing skills.
- Calculate a skill-matching percentage to help candidates understand their suitability for a role.

5. AI-Powered Job Recommendations

- Analyze candidate skills against available job requirements.
- Rank relevant opportunities based on matching percentages.
- Display the top matching opportunities.

6. AI Career Guidance Chatbot

- Provides career-related guidance through a conversational interface.
- Helps with resume improvement, interview preparation, job searching, and learning roadmaps.
- Uses Google's Gemini API to generate responses.

7. Job Application Management

- Apply for available opportunities.
- Track submitted applications.
- Recruiters can manage applications received for their listings.

8. Saved Jobs

- Save interesting opportunities.
- Access saved listings later.

Technology Stack

Category| Technologies
Backend| Python, Django
Frontend| HTML, CSS, JavaScript
Database| PostgreSQL
AI Integration| Google Gemini API
PDF Processing| PyMuPDF
Environment Management| Python Virtual Environment, python-dotenv
Version Control| Git, GitHub

Project Structure

Career-Connect/
│
├── accounts/
├── job_and_internship_portal/
├── static/
├── templates/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── transfer_data.py

Installation & Setup

Prerequisites

- Python 3.10 or later
- PostgreSQL
- Git
- Google Gemini API key

1. Clone the Repository

git clone https://github.com/jhansi-rani29/Career-Connect.git
cd Career-Connect

2. Create a Virtual Environment

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure Environment Variables

Create a ".env" file in the project root using ".env.example" as a reference.

Add your own credentials:

GEMINI_API_KEY=your_gemini_api_key
DJANGO_SECRET_KEY=your_django_secret_key
DB_PASSWORD=your_postgresql_password

Do not upload your actual ".env" file or credentials to GitHub.

5. Configure PostgreSQL

Create a PostgreSQL database named:

career_connect_db

Ensure your database name, username, password, host, and port match your Django database configuration.

6. Apply Migrations

python manage.py migrate

7. Create a Superuser

python manage.py createsuperuser

8. Run the Development Server

python manage.py runserver

Open the application in your browser:

http://127.0.0.1:8000/

AI Integration

Career Connect integrates Google's Gemini API for conversational career guidance.

The resume matching and job recommendation features use Python-based skill extraction and comparison to identify relevant opportunities and highlight missing skills.

This separates deterministic skill matching from generative AI career guidance.

Security

- Sensitive credentials are managed through environment variables.
- ".env" is excluded from version control.
- ".env.example" provides a template for required configuration.
- Uploaded user files are excluded from the public repository.

Future Enhancements

- Advanced semantic resume-to-job matching.
- Personalized learning recommendations based on skill gaps.
- Improved recruiter analytics and application management.
- Deployment with production-ready security and configuration.
- Expanded AI-assisted career support.

Author -
Jhansi Rani

GitHub: "jhansi-rani29" (https://github.com/jhansi-rani29)

Project Repository: "Career Connect" (https://github.com/jhansi-rani29/Career-Connect)

---

Career Connect – Connecting talent with opportunities through intelligent career support.
