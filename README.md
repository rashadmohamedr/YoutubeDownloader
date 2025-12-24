# YouTube Downloader 

A Django-based web application that allows users to download YouTube videos in various resolutions with real-time streaming. Built with a focus on performance, efficiency, and user experience.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.1.3-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- **Video Information Fetching**: Get video details including title, description, thumbnail, and view count
- **Multiple Resolution Options**: Download videos in 360p, 480p, 720p, 1080p, or 1440p
- **Real-time Streaming**: Videos are streamed directly to the user without server-side storage
- **Memory Efficient**: Uses chunked streaming to minimize server memory usage
- **Clean UI**: Modern, responsive interface with intuitive controls
- **No Storage Required**: Files are piped directly from yt-dlp to the client

## 🎯 Technical Highlights

- **Zero-buffering architecture**: Uses `subprocess.Popen` with `bufsize=0` for immediate streaming
- **Efficient resource usage**: No temporary files, no disk I/O, minimal memory footprint
- **Process management**: Proper cleanup of subprocesses and file handles
- **Security**: CSRF protection, URL validation, secure subprocess handling

## 🛠️ Technologies Used

- **Backend**: Django 5.1.3
- **Video Processing**: yt-dlp
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Server**: Gunicorn (Production ready)
- **Database**: SQLite (Development) / PostgreSQL (Production ready)

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- yt-dlp

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/youtube-downloader.git
   cd youtube-downloader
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

4. **Set up environment variables** (optional)
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run migrations**
   ```bash
   cd app
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   
   Open your browser and navigate to `http://127.0.0.1:8000`

## 🐳 Docker Deployment (Optional)

```bash
docker build -t youtube-downloader .
docker run -p 8000:8000 youtube-downloader
```

## 📁 Project Structure

```
YoutubeDownloader/
├── app/
│   ├── app/                    # Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── theSite/               # Main application
│   │   ├── templates/
│   │   │   └── index.html     # Frontend template
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── forms.py           # Form definitions
│   │   ├── models.py
│   │   ├── services.py        # Core download logic
│   │   ├── urls.py
│   │   └── views.py           # Request handlers
│   └── manage.py
├── requirements.txt
├── .gitignore
├── .env.example
├── LICENSE
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root (optional):

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Production Settings

For production deployment:

1. Set `DEBUG=False` in `.env`
2. Configure `ALLOWED_HOSTS` with your domain
3. Use PostgreSQL instead of SQLite
4. Set up a proper web server (Nginx + Gunicorn)
5. Configure static files serving

## 🎯 Usage

1. **Paste URL**: Enter a YouTube video URL in the search bar
2. **Get Info**: Click "Get Video" to fetch video information
3. **Select Quality**: Choose your preferred resolution (360p to 1440p)
4. **Download**: Click the resolution button to start streaming download

## 🏗️ Architecture

### Streaming Pipeline

```
YouTube → yt-dlp → subprocess.Popen → Django StreamingHttpResponse → User Browser
```

The application uses:
- `bufsize=0` in subprocess for unbuffered output
- `StreamingHttpResponse` for chunked transfer encoding
- 8KB chunk size for optimal performance
- Automatic process cleanup on disconnect

### Key Components

- **services.py**: Core business logic for fetching info and streaming downloads
- **views.py**: Request handling and form processing
- **forms.py**: Django form definitions with resolution choices
- **index.html**: Responsive frontend with download status indicators

## 🔒 Security Features

- CSRF protection enabled
- URL validation via Django forms
- Secure subprocess handling with proper cleanup
- No video storage on server (zero data retention)
- Process termination on client disconnect

## 🚧 Known Limitations

- Some videos may not be downloadable due to regional restrictions
- Age-restricted videos require authentication
- Very long videos may take time to start streaming (depending on format availability)
- Some 1080p+ videos require merging audio/video streams

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is for educational purposes only. Please respect YouTube's Terms of Service and copyright laws. Only download videos you have permission to download.

## 👤 Author

**Rashad El Taher**

- GitHub: [@rashadmohamedr](https://github.com/rashadmohamedr)

## 🙏 Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) for the excellent video downloading functionality
- Django community for the robust framework
- All contributors who help improve this project

## 📊 Performance Metrics

- **Memory Usage**: < 50MB during download
- **Start Time**: Video streaming starts within 2-3 seconds
- **Disk I/O**: Zero (pure streaming, no file writes)
- **Concurrent Downloads**: Supports multiple simultaneous users
