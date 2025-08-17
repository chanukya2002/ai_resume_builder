# AI Resume Builder

A Django-based web application that uses AI (Gemini LLM) to automatically generate professional resumes from user profiles and LaTeX templates.

## Features

- **User Authentication**: Registration, login, and profile management
- **Profile Management**: Comprehensive user profiles with resume details
- **LaTeX Templates**: Multiple professional resume templates
- **AI-Powered Generation**: Uses Google's Gemini LLM to generate personalized resumes
- **Customization**: User-defined customization requests for AI processing
- **Download**: Generated resumes available for download as LaTeX files
- **MySQL Database**: Reliable relational database with MongoDB configuration available

## Technology Stack

- **Backend**: Django 4.2.7 + Django REST Framework
- **Database**: MySQL (primary) with MongoDB configuration available
- **AI**: Google Gemini Pro LLM
- **Authentication**: Django's built-in authentication system
- **API**: RESTful API endpoints

## Prerequisites

- Python 3.8+
- MySQL Server (5.7+ or 8.0+)
- MongoDB Server (optional, for future features)
- Google Gemini API key

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-resume-builder
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env_example.txt .env
   # Edit .env with your actual values
   ```

5. **Configure MySQL Database**
   - Install MySQL Server locally or use a cloud service
   - Create a database named `resume_builder`
   - Update the `.env` file with your MySQL connection details

6. **Configure MongoDB (Optional)**
   - Install MongoDB locally or use MongoDB Atlas
   - Update the `.env` file with your MongoDB connection details
   - MongoDB is configured but not used as the primary database

7. **Get Gemini API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create an API key
   - Add it to your `.env` file

## Configuration

Create a `.env` file in the project root with the following variables:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True

# MySQL Database Settings (Primary Database)
MYSQL_NAME=resume_builder
MYSQL_USER=root
MYSQL_PASSWORD=your-mysql-password
MYSQL_HOST=localhost
MYSQL_PORT=3306

# MongoDB Server Details (for future use or specific features)
MONGODB_NAME=resume_builder_mongo
MONGODB_HOST=localhost
MONGODB_PORT=27017
MONGODB_USERNAME=
MONGODB_PASSWORD=

# Gemini AI Settings
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-pro
```

## Database Setup

1. **Create MySQL Database**
   ```sql
   CREATE DATABASE resume_builder CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

4. **Populate sample templates**
   ```bash
   python manage.py populate_templates
   ```

## Running the Application

1. **Start the development server**
   ```bash
   python manage.py runserver
   ```

2. **Access the application**
   - Main site: http://localhost:8000
   - Admin panel: http://localhost:8000/admin
   - API endpoints: http://localhost:8000/api/

## API Endpoints

### Authentication
- `POST /api/users/register/` - User registration
- `POST /api/users/login/` - User login
- `POST /api/users/logout/` - User logout
- `GET /api/users/me/` - Current user info
- `GET /api/users/profile/` - User profile
- `PUT /api/users/profile/` - Update profile

### Templates
- `GET /api/templates/` - List available templates
- `GET /api/templates/{id}/` - Get template details

### Resume Generation
- `POST /api/resumes/generate/` - Generate new resume
- `GET /api/resumes/generated/` - List generated resumes
- `GET /api/resumes/generated/{id}/` - Get resume details
- `GET /api/resumes/download/{id}/` - Download resume as LaTeX

## Project Structure

```
ai-resume-builder/
├── resume_builder/          # Main Django project
├── users/                   # User management app
├── templates_manager/       # LaTeX template management
├── resumes/                 # Resume generation app
├── static/                  # Static files
├── media/                   # User uploads
├── templates/               # HTML templates
├── requirements.txt         # Python dependencies
├── manage.py               # Django management script
└── README.md               # This file
```

## Usage Workflow

1. **User Registration**: Users create accounts with username and email
2. **Profile Completion**: Users fill out comprehensive resume profiles
3. **Template Selection**: Users choose from available LaTeX templates
4. **Customization**: Users specify any custom requirements
5. **AI Generation**: Gemini LLM processes the template and profile data
6. **Download**: Users download the generated LaTeX resume

## Customization Examples

Users can request customizations like:
- "Add detailed descriptions to projects"
- "Make the font bigger"
- "Add skills from my project descriptions"
- "Enhance the summary with more details"
- "Use a different color scheme"

## LaTeX Templates

The application includes several professional templates:
- **Modern Professional**: Clean, modern design with colors
- **Classic Academic**: Traditional academic style
- **Creative**: Artistic and unique layouts
- **Minimal**: Simple and focused design

## Database Notes

- **Primary Database**: MySQL is used for all Django models and data storage
- **MongoDB Configuration**: Available in settings for future features or specific use cases
- **Data Migration**: All existing functionality works with MySQL
- **Performance**: MySQL provides excellent performance for relational data

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue on the GitHub repository.

## Future Enhancements

- PDF generation from LaTeX
- More template categories
- Advanced customization options
- Template preview functionality
- Bulk resume generation
- Integration with job platforms
- MongoDB integration for specific features (document storage, etc.) 