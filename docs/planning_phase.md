📸 Instagram-Style App — Planning Phase

(Working hobby project inside playground)

🧭 1. Project Vision
🎯 Goal

Build a simple social photo-sharing app where users can:

Create accounts

Upload photos

View a feed

Like posts

Comment on posts

Follow users

👉 Think “Mini Instagram”, not full Instagram.

🧩 2. MVP Scope (VERY IMPORTANT)

We intentionally limit features so you actually finish.

✅ User Accounts

Register

Login

Logout

View profile

✅ Posts

Upload image

Add caption

Timestamp

Show posts in feed

✅ Social Interaction

Like posts

Comment on posts

Follow / unfollow users

❌ Not In MVP (Add Later)

Stories

Messaging

Reels / video

Notifications

Explore algorithm

AI recommendations

🏗️ 3. Tech Stack Decision
Backend

👉 FastAPI

Why:

Python friendly

Modern

Easy API building

Frontend

👉 React (Vite or Next.js)

Database

👉 PostgreSQL

Image Storage

👉 Cloudinary (beginner friendly)

Deployment

👉 Backend → Render or Railway
👉 Frontend → Vercel

📂 4. Project Folder Layout
playground/
└── instagram-clone/

    ├── backend/
    ├── frontend/
    ├── docs/
    └── README.md

🧠 5. Feature Breakdown Into Systems
👤 User System

Handles:

Authentication

Profiles

Followers

🖼️ Post System

Handles:

Image upload

Feed display

Captions

Timestamps

❤️ Interaction System

Handles:

Likes

Comments

Follows

🗄️ 6. Database Planning (Very Important Step)
Users Table
id
username
email
password
bio
profile_picture
created_at

Posts Table
id
user_id
image_url
caption
created_at

Likes Table
id
user_id
post_id

Comments Table
id
user_id
post_id
text
created_at

Followers Table
id
follower_id
following_id

🔌 7. API Endpoints Plan
Auth
POST /register
POST /login
GET /profile

Posts
POST /posts
GET /feed
GET /posts/{id}

Interactions
POST /like
POST /comment
POST /follow

🎨 8. UI Pages Plan
Public

Login page

Register page

Private

Feed page

Profile page

Upload post page

🧱 9. Development Milestones
⭐ Phase 1 — Backend Foundation

Setup FastAPI

Database connection

User auth

Basic post upload

⭐ Phase 2 — Frontend

React setup

Auth UI

Feed UI

⭐ Phase 3 — Social Features

Likes

Comments

Follow system

⭐ Phase 4 — Deployment

Cloud storage

Hosting

Environment variables

⚠️ 10. Risk Areas (From Experience)

These usually break beginner projects:

Image upload handling

Authentication logic

Frontend → backend communication

Deployment configs

We will tackle them carefully.

📅 Suggested Hobby Timeline

Since this is casual but serious:

Week 1 → Backend base
Week 2 → Frontend UI
Week 3 → Social features
Week 4 → Deployment

🧠 11. Learning Goals For You

This project will teach you:

Full stack architecture

REST API design

Authentication

Cloud storage

Deployment pipelines

Social media database design

⭐ Planning Phase Checklist

Before coding, you should have:

✅ Project vision
✅ MVP features
✅ Tech stack
✅ Database design
✅ API plan
✅ Folder structure
✅ Milestones

You now have all of these 👏

🚀 Next Step After Planning

We usually move to:

👉 System Design Phase
(where we draw relationships between tables and systems)

If you're ready, I suggest next we build:

👉 Database relationship diagram
👉 Backend architecture flow
👉 API contract structure