# Social Sphere

Social Sphere is a web application that allows users to search and analyze content across multiple social media platforms using the Exa API. The application provides a clean, modern interface for discovering social media content based on keywords or hashtags.

![Social Sphere Screenshot](<img width="2077" height="1255" alt="image" src="https://github.com/user-attachments/assets/60f3700b-7a33-4095-98ff-7c651824bad1" />
)

## Features

- Search across multiple social media platforms simultaneously
- Filter results by platform (Instagram, X/Twitter, YouTube, Pinterest)
- Clean, responsive UI with modern design
- Real-time search results with loading indicators

## Tech Stack

- **Frontend**: HTML, CSS (Tailwind CSS), JavaScript
- **Backend**: Python, Flask
- **API**: Exa API for social media content search

## Prerequisites

- Python 3.7+
- Exa API key (sign up at [exa.ai](https://exa.ai))

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/social-sphere.git
   cd social-sphere
   ```

2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   ```bash
   # On Windows
   set EXA_API_KEY=your_api_key_here
   
   # On macOS/Linux
   export EXA_API_KEY=your_api_key_here
   ```
   
   Alternatively, create a `.env` file in the project root (see `.env.example`).

## Usage

1. Start the Flask backend server:
   ```bash
   python app.py
   ```

2. Open `index.html` in your web browser or serve it using a local server.

3. Enter your search query and select the social media platforms you want to search.

4. Click the "Search" button to see results from the selected platforms.

## API Endpoints

### POST /search

Performs a search across specified social media platforms.

**Request Body:**
```json
{
  "query": "your search query",
  "domains": ["https://www.instagram.com", "https://twitter.com"]
}
```

**Response:**
```json
[
  {
    "title": "Result Title",
    "url": "https://platform.com/post/123",
    "snippet": "Result snippet or description..."
  },
  ...
]
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Exa API](https://exa.ai) for providing the search capabilities

- [Tailwind CSS](https://tailwindcss.com) for the UI framework
