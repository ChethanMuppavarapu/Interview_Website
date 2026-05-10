# AI Prep Hub 🚀

**Your complete AI career preparation platform — Free, SEO-optimized, and production-ready.**

## Table of Contents
1. [Project Overview](#project-overview)
2. [Tech Stack](#tech-stack)
3. [Folder Structure](#folder-structure)
4. [Quick Start (Local)](#quick-start-local)
5. [Frontend Deployment (Netlify)](#frontend-deployment-netlify)
6. [Backend Deployment (Render)](#backend-deployment-render)
7. [SEO Setup](#seo-setup)
8. [Google Search Console](#google-search-console)
9. [Google Analytics](#google-analytics)
10. [Google AdSense](#google-adsense)
11. [Future Scalability](#future-scalability)

---

## Project Overview

AI Prep Hub is a production-ready educational platform covering:
- AI Interview Preparation (500+ Q&A)
- Machine Learning Roadmaps
- Python for AI Tutorials
- Prompt Engineering
- Coding Practice
- Mock Interviews
- Resume & ATS Optimization

### Key Features
- ✅ SEO-optimized (meta tags, schema, sitemap, robots.txt)
- ✅ Mobile-first responsive design
- ✅ Google AdSense ready
- ✅ Google Policy compliant (Privacy Policy, T&C, Disclaimer, About, Contact)
- ✅ JWT Authentication
- ✅ Rate limiting & security headers
- ✅ SQLite → PostgreSQL migration ready
- ✅ Free hosting (Netlify + Render)

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3, Vanilla JS |
| Backend | FastAPI (Python) |
| Database | SQLite → PostgreSQL |
| Auth | JWT + bcrypt |
| Frontend Hosting | Netlify (Free) |
| Backend Hosting | Render (Free) |
| Version Control | Git + GitHub |

---

## Folder Structure

```
aiprephub/
├── frontend/
│   ├── index.html                    # Homepage
│   ├── robots.txt                    # SEO crawl directives
│   ├── sitemap.xml                   # XML sitemap
│   ├── pages/
│   │   ├── interview-questions.html
│   │   ├── ai-roadmaps.html
│   │   ├── python-for-ai.html
│   │   ├── prompt-engineering.html
│   │   ├── coding-practice.html
│   │   ├── mock-interview.html
│   │   ├── resume-ats.html
│   │   ├── ai-projects.html
│   │   ├── blog.html
│   │   ├── about.html
│   │   ├── contact.html
│   │   ├── privacy-policy.html
│   │   ├── terms.html
│   │   ├── disclaimer.html
│   │   ├── faq.html
│   │   ├── search.html
│   │   └── blog/
│   │       └── [article-slug].html
│   └── assets/
│       ├── css/
│       │   ├── main.css
│       │   └── interview.css
│       ├── js/
│       │   └── main.js
│       └── images/
│
├── backend/
│   ├── main.py                       # FastAPI app entry point
│   ├── requirements.txt
│   ├── .env.example
│   ├── database/
│   │   └── connection.py
│   ├── models/
│   │   └── models.py
│   ├── schemas/
│   │   └── schemas.py
│   ├── routes/
│   │   ├── blogs.py
│   │   ├── interview_questions.py
│   │   ├── users.py
│   │   ├── admin.py
│   │   ├── contact.py
│   │   └── search.py
│   └── utils/
│       └── security.py
│
├── netlify.toml                      # Netlify config
├── render.yaml                       # Render config
├── .gitignore
└── README.md
```

---

## Quick Start (Local)

### Frontend (Static)

```bash
# Option 1: VS Code Live Server (recommended for development)
# Install "Live Server" extension, right-click index.html → Open with Live Server

# Option 2: Python simple server
cd frontend
python -m http.server 5500
# Visit http://localhost:5500
```

### Backend (FastAPI)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate          # Linux/Mac
# venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
cp .env.example .env
# Edit .env with your values

# Run development server
uvicorn main:app --reload --port 8000

# API docs available at:
# http://localhost:8000/api/docs
```

---

## Frontend Deployment (Netlify) — FREE

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit — AI Prep Hub"
git remote add origin https://github.com/yourusername/aiprephub.git
git push -u origin main
```

### Step 2: Deploy on Netlify
1. Go to [netlify.com](https://netlify.com) → Sign up free
2. Click **"Add new site"** → **"Import an existing project"**
3. Connect your GitHub account
4. Select your `aiprephub` repository
5. Build settings:
   - **Build command:** (leave empty or `echo done`)
   - **Publish directory:** `frontend`
6. Click **"Deploy site"**

### Step 3: Custom Domain (optional)
1. In Netlify dashboard → **Domain settings**
2. Add your custom domain
3. Netlify provides free SSL automatically

---

## Backend Deployment (Render) — FREE

### Step 1: Prepare
```bash
# Make sure render.yaml is in root of repo
# Ensure requirements.txt is in backend/ folder
```

### Step 2: Deploy on Render
1. Go to [render.com](https://render.com) → Sign up free
2. Click **"New"** → **"Blueprint"**
3. Connect GitHub → Select `aiprephub` repo
4. Render reads `render.yaml` automatically
5. Set environment variables in Render dashboard:
   - `SECRET_KEY` → auto-generated
   - `DATABASE_URL` → from free PostgreSQL (auto-linked)

### Step 3: Update Frontend API URL
In your JS files, update the API base URL:
```javascript
const API_BASE = 'https://aiprephub-api.onrender.com/api/v1';
```

---

## SEO Setup

### 1. Update Base URLs
Replace all instances of `https://aiprephub.com` with your actual domain in:
- `index.html` (canonical, OG tags)
- All page files
- `sitemap.xml`
- `robots.txt`

### 2. Structured Data (Already Included)
- Organization schema ✅
- WebSite schema with SearchAction ✅
- FAQ schema ✅
- BreadcrumbList schema ✅
- Article schema (add to each blog post) ✅

### 3. Add Analytics
In `<head>` of each page, add before closing `</head>`:
```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

---

## Google Search Console

1. Go to [search.google.com/search-console](https://search.google.com/search-console)
2. Add property → enter your domain
3. Verify ownership (HTML file method → upload to `frontend/` folder)
4. Submit sitemap: `https://yourdomain.com/sitemap.xml`
5. Monitor indexing, performance, and errors

---

## Google Analytics

1. Go to [analytics.google.com](https://analytics.google.com)
2. Create account → Add property → Web
3. Copy Measurement ID (G-XXXXXXXXXX)
4. Add the Analytics snippet to all HTML pages (see SEO Setup above)

---

## Google AdSense

### Requirements (must meet before applying):
- ✅ Original, quality content
- ✅ Privacy Policy page
- ✅ About Us page
- ✅ Contact page
- ✅ Terms & Conditions
- ✅ No copied/scraped content
- ✅ Mobile-friendly
- ✅ HTTPS

### Application Steps:
1. Go to [adsense.google.com](https://adsense.google.com)
2. Sign in with Google account
3. Add site URL
4. Add AdSense code to `<head>` of each page:
   ```html
   <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script>
   ```
5. Wait for approval (typically 1–4 weeks)
6. After approval, create ad units and place them in your pages

### Ad Placement Tips (Policy Compliant):
- Place ads between content sections, not in the middle of sentences
- Don't place ads near navigation or clickable elements
- Maximum 3 ad units per page for best UX
- Use responsive ad units

---

## Migrating from SQLite to PostgreSQL

When you're ready to scale:

1. On Render, create a free PostgreSQL database
2. Get the connection string
3. Set `DATABASE_URL` environment variable on Render
4. Run Alembic migrations:
```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

---

## Future Scalability

### Short-term (free tier)
- Add more interview questions via admin panel
- Write more blog articles (target long-tail keywords)
- Add Google Analytics events tracking

### Medium-term
- Add user accounts (bookmark questions, track progress)
- Email newsletter (Mailchimp free tier — 500 subscribers)
- AI-powered mock interview (OpenAI API)

### Long-term
- Premium subscription (Stripe payments)
- Video courses
- Community forum
- Mobile app (PWA first, then React Native)
- Upgrade to PostgreSQL + Redis caching
- CDN for images (Cloudflare free tier)

---

## Content Strategy (for SEO)

### Target Keywords
- "AI interview questions 2025"
- "machine learning interview questions"
- "Python for AI beginners"
- "prompt engineering guide"
- "AI engineer roadmap"
- "deep learning interview questions"

### Content Schedule
- 2 blog posts per week minimum
- Update interview questions monthly
- Add new roadmaps quarterly

### EEAT (Google's Quality Guidelines)
- **Experience:** Add author bios with AI/ML experience
- **Expertise:** Cite sources, include code examples
- **Authoritativeness:** Get backlinks from AI communities
- **Trustworthiness:** Maintain all legal pages, be transparent

---

## Support

- 📧 Email: contact@aiprephub.com
- 🐛 Issues: GitHub Issues tab
- 📖 Docs: This README

---

*Built with ❤️ for the AI learning community. Free forever.*
