# YouthSphere

A Django web application featuring a community feed, study-buddy matchmaking (`BuddyProfile`, `MatchAction`, `BuddyMatch`), HTMX interactions, and Tailwindcss v4 styling.

--**Backend:** Python, Django, Sqlite
--**Frontend:** Django Templates, HTMX, Tailwindcss b4 (`@tailwindcss/cli`)

## Setup & Rul Locally

### 1. Clone and create a virtual environment
```bash
git clone <>
cd Youthsphare
python -m venv .vev
# Windows (Powershell):
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
```
### 2. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3. Apply database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Start the Django development server
```bash
python manage.py runserver
npm run dev
```

## Screenshots & Demo

### Feed
![](docs/images/feed.png)
![](docs/images/confession_feed.png)
![](docs/images/menu.png)
![](docs/images/windows_screen.png)

### Study Buddy Matchmaking
![](docs/images/buddy_matchmaking.png)

### Polls
![](docs/images/polls.png)

### Profile
![](docs/images/profile.png)

### Resources Sharing
![](docs/images/resources.png)

### Settings
![](docs/images/setting.png)

### Senior Guidence
![](docs/images/guidence.png)

### Community Or Hubs
![](docs/images/hub.png)

### Notice Or Opportunities Or Career
![](docs/images/opportunities.png)