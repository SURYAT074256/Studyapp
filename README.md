Project Summary
Overview:-
A comprehensive web application built with Django that helps students manage their
studies by providing tools for notes, homework tracking, to-do lists, and educational
resource searches.

Core Features

Technical Implementation

Backend :
➢ Django Framework (Python)
➢ SQLite Database
➢ User Authentication
➢ API Integrations

Frontend :
➢ Bootstrap CSS
➢ Responsive Design
➢ Interactive UI
➢ Dynamic Content Loading

External APIs
➢ Dictionary API for word definitions
➢ Wikipedia API for article searches

➢ YouTube Search for educational videos

User Benefits
1. Centralized study management
2. Easy resource access
3. Task organization
4. Progress tracking
5. Userfriendly interface

Key Achievements
1. Secure user authentication
2. Responsive design
3. Multiple API integrations
4. Efficient data management
5. Userspecific content

The Student Study Portal is a comprehensive web application built using Django that
provides students with various study tools and resources in one centralized platform.

Key Features
1. Notes Management
Create, view, and delete study notes
Organized by title and description
Timestamp tracking for creation

2. Homework Tracker
Track assignments with subjects and due dates
Mark homework as completed/incomplete
Store detailed descriptions

3. Todo List
Create and manage tasks
Toggle completion status
Simple task organization

4. Dictionary Tool
Word lookup functionality
Provides definitions, phonetics, and examples
Uses external dictionary API

5. Wikipedia Integration
Search Wikipedia articles
Display article summaries
Direct links to full articles

6. YouTube Search
Search educational videos
Display video thumbnails and details
Direct links to videos

Technical Implementation

Key Classes

1. Models
python
class Notes:
user: ForeignKey (User)
title: CharField
description: TextField
created: DateTimeField

class Homework:
user: ForeignKey (User)
subject: CharField
title: CharField
description: TextField
due: DateTimeField
is_finished: BooleanField

class Todo:
user: ForeignKey (User)
title: CharField
is_finished: BooleanField

2. Forms
python
class NotesForm:
title: Form field
description: Form field

class HomeworkForm:
subject: Form field
title: Form field
description: Form field
due: DateTimeField

Key Attributes

1. Authentication
Login required decorator
Userspecific content
Session management

2. Database Relations
Foreign Key relationships
User associations
Cascading deletions

3. Template Structure
Base template inheritance

Bootstrap integration
Responsive design

Technologies Used
✓ Django Framework
✓ SQLite Database
✓ Bootstrap CSS
✓ External APIs:
✓ Dictionary API
✓ Wikipedia API
✓ YouTube Search API

Here are the key functions, classes, and attributes used in our Student Study Portal:
1. Models (Database Tables)
python
class Notes:
Attributes
user = ForeignKey # Links notes to user
title = CharField # Store note title
description = TextField # Store note content
created = DateTimeField # Timestamp

class Homework:
user = ForeignKey
subject = CharField
title = CharField
due = DateTimeField
is_finished = BooleanField # Track completion

class Todo:
user = ForeignKey
title = CharField
is_finished = BooleanField
2. Key View Functions
python
@login_required # Decorator for authentication
def notes(request):
# Handles CRUD operations for notes

def homework(request):
# Manages homework assignments

def dictionary(request):
# Interfaces with dictionary API

def wiki(request):
# Handles Wikipedia searches

def youtube(request):
# Manages YouTube video searches
3. Form Classes
python
class NotesForm(forms.ModelForm):
# Form for creating/editing notes

class Meta:
model = Notes
fields = ['title', 'description']

class HomeworkForm(forms.ModelForm):
# Form for homework assignments
class Meta:
model = Homework
fields = ['subject', 'title', 'due']
4. Key Decorators
python
@login_required # Ensures user authentication
5. External APIs
# Dictionary API
requests.get(url) # Get word definitions

# Wikipedia API
wikipedia.page() # Search Wikipedia

# YouTube Search
VideosSearch() # Search YouTube videos

6. Template Tags
html
{% extends %} # Template inheritance
{% block %} # Content blocks
{% if %} # Conditional rendering
{% for %} # Loop through data
{{ variable }} # Display variables

7. URL Patterns
path('', views.home) # Home page
path('notes/', views.notes) # Notes section
path('homework/', views.homework) # Homework section
8. Authentication Functions
login_required # Decorator
LoginView # Handle login
LogoutView # Handle logout

Project Structure
studyapp/
├── dashboard/
│ ├── templates/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ └── urls.py
├── static/
│ └── images/
├── manage.py
└── studyapp/
├── settings.py
└── urls.py

Security Features
1. CSRF Protection
2. User Authentication
3. Form Validation
4. Secure Password Storage

Key Components Explanation

1. Models
User Model: Django's builtin user authentication
Notes Model: Stores study notes with timestamps
Homework Model: Manages assignments and deadlines
Todo Model: Handles task management

2. Views
Functionbased views with authentication
CRUD operations for each feature
API integrations for external services

3. Forms
Form validation
Bootstrap styling integration
Custom widgets and fields

4. Templates
Responsive design
Template inheritance
Dynamic content rendering

Best Practices Implemented
1. DRY (Don't Repeat Yourself) Principle
2. Separation of Concerns
3. User Authentication
4. Error Handling
5. Clean Code Structure
This project demonstrates a practical implementation of Django's core features while
providing useful functionality for students. It shows proper use of Django's MVT
(ModelViewTemplate) architecture and integration with external services.

1. Django Framework
Pythonbased web framework
Features:
Builtin admin interface
ORM (ObjectRelational Mapping)
URL routing system
Template engine
Form handling
Authentication system
Used in project for:
Database models (Notes, Homework, Todo)

User authentication
Form processing
URL routing
Template rendering

2. SQLite Database
Lightweight, serverless database
Features:
Selfcontained
Zeroconfiguration
Reliable
Built into Django
Used in project for:
Storing user data
Managing notes
Tracking homework
Todo lists
Search history

3. Bootstrap CSS
Frontend framework
Features:
Responsive grid system
Prestyled components
Mobilefirst approach
Easy customization

Used in project for:
Navigation bar
Cards for content
Forms styling
Buttons and alerts
Responsive layout

4. External APIs

a) Dictionary API
```python
# URL: https://api.dictionaryapi.dev/api/v2/entries/en/
Free dictionary API
Features:
Word definitions
Phonetics
Examples
Synonyms
Used in project for:
Word lookups
Definitions display

b) Wikipedia API
```python
# Using wikipediaapi package

Access Wikipedia content
Features:
Article summaries
Full content
Search functionality
Used in project for:
Topic searches
Article summaries
Reference links

c) YouTube Search API
python
# Using youtubesearchpython
Search YouTube videos
Features:
Video search
Metadata retrieval
Thumbnail access
Used in project for:
Educational video search
Video previews
Direct video links

5. Integration Examples
python
Dictionary API Integration

def dictionary(request):
response = requests.get(f'https://api.dictionaryapi.dev/api/v2/entries/en/{word}')
data = response.json()

Wikipedia Integration
def wiki(request):
search = wikipedia.page(text)
content = search.summary

YouTube Integration
def youtube(request):
videos = VideosSearch(search_query, limit=10)
results = videos.result()

6. Key Benefits
Django: Rapid development, security
SQLite: Easy setup, no configuration
Bootstrap: Professional UI, responsive design
APIs: Extended functionality, realtime data

7. Security Considerations
Django's builtin security features
API rate limiting
Data validation
User authentication
CSRF protection

8. Performance Aspects
SQLite for small to medium scale
Clientside caching with Bootstrap
API response optimization
Efficient database queries
Key commands to run this Project using Command Prompt
mkdir studyapp
cd studyapp
python m venv env
env\Scripts\activate
pip install django
djangoadmin startproject studentportal
cd studentportal
python manage.py startapp student_dashboard
python manage.py makemigrations
pip install youtube-search-python --no-cache-dir
pip install "youtube-search-python==1.6.6"
pip install google-auth-oauthlib
pip install google-auth-httplib2
pip install google-api-python-client
pip install Wikipedia
pip install requests
python manage.py runserver
The Student Study Portal demonstrates successful implementation of modern web
development technologies while providing practical value to students. It serves as a

foundation for future educational technology projects and can be expanded to meet
growing user needs.
