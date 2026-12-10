## What this is

YouthSphere is a Django community platform for students and young people. It combines social feeds, confessions, study-buddy matchmaking, polls, resources, mentorship, hubs, and career opportunities in one application.

## Stack

- **Languages:** Python, HTML, CSS, JavaScript
- **Framework:** Django 6.1
- **Database:** SQLite
- **Frontend:** Django templates, HTMX, Tailwind CSS 4
- **Supporting packages:** Pillow, Requests, asgiref, charset-normalizer

## Main features

- Community posts, likes, comments, and anonymous confessions
- Study-buddy profiles, match requests, and matched connections
- Interactive polls
- Profile management and account settings
- Shared learning resources
- Mentorship and senior guidance
- Community hubs
- Notices, internships, and career opportunities
- Real-time messaging support
- Responsive Tailwind CSS interface with HTMX interactions

## Project structure

```text
Youthsphare/       Django project settings and root URLs
accounts/          Authentication and account-related views
users/             User profiles and profile information
posts/             Community posts, likes, and comments
hubs/              Student community hubs
matchmakings/      Buddy profiles and matchmaking
mentorship/        Mentorship and guidance functionality
resources/         Study resources and downloads
polls/             Poll creation and voting
opportunities/     Careers, notices, and opportunities
real_time/         Real-time messaging functionality
templates/         Shared Django HTML templates
static/            CSS, JavaScript, and static assets
docs/images/       Application screenshots
manage.py          Django management entry point
requirements.txt   Python dependencies
package.json       Tailwind CSS build configuration
```

**How it fits together:** Requests enter through `Youthsphare/urls.py`, which delegates each feature to dedicated Django apps. Views render templates from the shared `templates/` directory and query SQLite models for posts, profiles, matches, polls, and other features. HTMX updates page fragments, while Tailwind CSS 4 generates the interface styles.

## How to run it

```bash
git clone https://github.com/gunrajkumar015-oss/YouthSphare.git
cd YouthSphare

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
npm install

python manage.py makemigrations
python manage.py migrate
```

Start both processes in separate terminals:

```bash
python manage.py runserver
npm run dev
```

Then open `http://127.0.0.1:8000/`.

## Screenshots

### Community feed

![Community feed](docs/images/feed.png)

### Confessions feed

![Confessions feed](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/confession_feed.png)

### Navigation menu

![Navigation menu](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/menu.png)

### Study buddy matchmaking

![Study buddy matchmaking](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/buddy_matchmaking.png)

### Polls

![Polls](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/polls.png)

### Profile

![Profile](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/profile.png)

### Resources

![Resources sharing](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/resources.png)

### Settings

![Settings](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/setting.png)

### Senior guidance

![Senior guidance](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/guidence.png)

### Community hubs

![Community hubs](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/hub.png)

### Opportunities

![Opportunities](https://raw.githubusercontent.com/gunrajkumar015-oss/YouthSphare/main/docs/images/opportunities.png)
