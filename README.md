# The Alterverse 🌌

An alternate reality simulator social network where users can interact with each other across different parallel realities.

## Features

- **Multiple Alternate Realities**: Explore and interact across different parallel dimensions
- **Reality-Specific Feeds**: Each reality has its own social feed where users can post and interact
- **User Authentication**: Registration and login system with secure password hashing
- **Reality Switching**: Seamlessly switch between different alternate realities
- **Post Interactions**: Create posts, like content, and engage with other users
- **Modern UI**: Beautiful, responsive interface with a futuristic aesthetic
- **API Endpoints**: RESTful API for accessing posts and realities data

## Pre-configured Realities

The application comes with 5 pre-configured alternate realities:

1. **Prime Reality** - The baseline reality we all know
2. **Cyberpunk 2077** - High-tech, low-life future
3. **Medieval Fantasy** - A world of magic and knights
4. **Post-Apocalyptic** - Survival after the fall
5. **Steampunk** - Victorian era with advanced technology

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**:
   ```bash
   cd "c:\Users\sarve\Documents\Desktop Contents\GitHub Repositories\the-alterverse"
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Access the application**:
   Open your web browser and navigate to: `http://localhost:5000`

## Usage

### Registration

1. Click "Join the Alterverse" on the home page
2. Fill in your username, email, and password
3. Click "Create Account"
4. You'll be automatically logged in and redirected to the feed

### Navigation

- **Home Page**: Landing page with app information
- **Login**: Sign in with existing credentials
- **Register**: Create a new account
- **Feed**: Main social feed for the current reality
- **Logout**: Sign out of your account

### Using the Social Network

1. **Switch Realities**: Click on different realities in the sidebar to switch between them
2. **Create Posts**: Write and share posts in the current reality
3. **Like Posts**: Click the heart button to like posts
4. **View Feeds**: Each reality has its own separate feed

## API Endpoints

### Get Posts
```
GET /api/posts?reality_id=<id>
```
Returns all posts for a specific reality in JSON format.

### Get Realities
```
GET /api/realities
```
Returns all available realities in JSON format.

## Project Structure

```
the-alterverse/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   └── feed.html         # Social feed page
└── static/               # Static assets
    ├── css/
    │   └── style.css     # Main stylesheet
    └── js/
        └── script.js     # JavaScript functionality
```

## Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password_hash`: Hashed password
- `current_reality_id`: Foreign key to current reality

### Realities Table
- `id`: Primary key
- `name`: Reality name
- `description`: Reality description
- `color`: Theme color for the reality

### Posts Table
- `id`: Primary key
- `content`: Post content
- `timestamp`: Post creation time
- `user_id`: Foreign key to author
- `reality_id`: Foreign key to reality
- `likes`: Number of likes

## Security Notes

- Passwords are hashed using Werkzeug's security functions
- Session management handled by Flask-Login
- **Important**: Change the `SECRET_KEY` in `app.py` for production use
- Consider implementing CSRF protection for production
- Add rate limiting for API endpoints in production

## Future Enhancements

- User profiles and avatars
- Direct messaging between users
- Comments on posts
- Custom reality creation
- Image/video posts
- Real-time notifications
- Mobile app
- Advanced search functionality
- Reality-specific themes and customization

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify the port in `app.py`:
```python
app.run(debug=True, port=5001)  # Change to available port
```

### Database Issues
If you encounter database issues, delete the existing `alterverse.db` file and restart the application to recreate the database.

### Dependency Issues
Make sure you're using Python 3.8 or higher. If you encounter dependency conflicts, try creating a fresh virtual environment.

## License

This project is open source and available for educational purposes.

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.
