# Irish Clans Heritage Explorer

A beautiful, modern web application for exploring Irish clan heritage, history, and genealogy.

## Project Overview

The Irish Clans Heritage Explorer is a Flask-based web application that allows users to discover comprehensive information about Irish clans and their ancestral heritage. The application features clan-specific details including descriptions, origins, mottos, coats of arms, notable figures, and historical context.

## Features

### Core Functionality
- **Clan Search**: Search through 100+ authentic Irish clans with real-time suggestions
- **Random Discovery**: Explore random clans to learn about Irish heritage
- **Comprehensive Data**: Detailed information including:
  - Clan origins and territories
  - Mottos in original language (Irish Gaelic, Latin) with translations
  - Dynasty and founding era information
  - Chiefs' seats and principal territories
  - Notable historical figures
  - Coat of arms imagery

### User Experience
- **Modern Celtic Design**: Rich emerald and gold color palette with Celtic-inspired visual elements
- **Responsive Layout**: Optimized for desktop, tablet, and mobile devices
- **Search Suggestions**: Real-time autocomplete with debounced API calls
- **Smooth Animations**: Fade-in and slide-in effects for enhanced interactivity
- **Accessibility**: Keyboard shortcuts, ARIA labels, and screen reader support

## Technology Stack

### Backend
- **Python 3.x** - Core programming language
- **Flask** - Web framework
- **Requests** - HTTP library for external API calls
- **Werkzeug** - WSGI utilities and middleware

### Frontend
- **Vanilla JavaScript** - Client-side interactivity (ES6+ class-based architecture)
- **Bootstrap 5.3.2** - Responsive UI framework
- **Font Awesome 6.4.0** - Icon library
- **Google Fonts** - Merriweather (serif) and Open Sans (sans-serif)

### Data Sources
- **Primary**: Comprehensive local JSON database with 100+ Irish clans
- **Fallback**: Wikipedia REST API for additional information
- **Images**: Wikipedia Commons for coat of arms imagery

## Project Structure

```
Irish-Clans/
├── app.py                 # Flask application and API routes
├── clan_data.py          # Clan data loader and search functionality
├── clan_data.json        # Comprehensive clan database
├── main.py               # Application entry point
├── templates/
│   └── index.html        # Main application template
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles and design system
│   └── js/
│       └── app.js        # Frontend JavaScript application
├── pyproject.toml        # Python project configuration
├── uv.lock               # Dependency lock file
├── replit.md             # Original Replit documentation
└── CLAUDE.md             # This file - comprehensive documentation

```

## Setup and Installation

### Prerequisites
- Python 3.11 or higher
- pip or uv package manager

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Irish-Clans
   ```

2. **Install dependencies**
   ```bash
   pip install flask requests werkzeug
   ```

   Or if using uv:
   ```bash
   uv sync
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the application**
   Open your browser to `http://localhost:5000`

## Architecture

### Backend Architecture

#### Flask Application (app.py)
- RESTful API design
- Three main endpoints:
  - `GET /` - Serves the main application
  - `GET /api/clan/<clan_name>` - Retrieves specific clan information
  - `GET /api/clan/random` - Returns a random clan
  - `GET /api/search?q=<query>` - Searches clans by name
- In-memory caching for Wikipedia API responses (1 hour TTL)
- Comprehensive error handling with user-friendly messages
- ProxyFix middleware for deployment behind reverse proxies

#### Clan Data Loader (clan_data.py)
- Flexible search with multiple matching strategies
- Handles name variations (O', Mac, Mc prefixes)
- Efficient indexing for fast lookups
- Format conversion for API responses

### Frontend Architecture

#### Single Page Application (app.js)
- ES6 class-based architecture
- State management for current clan display
- Debounced search (300ms delay)
- XSS protection with HTML escaping
- Error handling and loading states
- Keyboard shortcuts (Ctrl/Cmd+K for search, Escape to clear)

#### Design System (style.css)
- CSS custom properties for theming
- Modular component styles
- Responsive breakpoints
- Animation keyframes
- Print-friendly styles
- Accessibility enhancements

## API Documentation

### Get Clan Information
```
GET /api/clan/<clan_name>
```
Returns detailed information about a specific clan.

**Response:**
```json
{
  "name": "O'Neill",
  "origin": "Ulster (Tyrone)",
  "motto": {
    "original": "Lamh Dearg Érin",
    "translation": "The Red Hand of Ireland",
    "language": "Irish Gaelic"
  },
  "dynasty": "Uí Néill",
  "founding_era": "10th century",
  "chiefs_seat": "Dungannon Castle",
  "surname_irish": "Ó Néill",
  "principal_territory": "Tír Eoghain",
  "notable_figures": [...],
  "coat_of_arms": "https://...",
  "source": "comprehensive_database"
}
```

### Get Random Clan
```
GET /api/clan/random
```
Returns a random clan from the database.

### Search Clans
```
GET /api/search?q=<query>
```
Returns matching clans based on the search query.

**Response:**
```json
{
  "results": [
    {"name": "O'Brien", "key": "obrien"},
    {"name": "O'Neill", "key": "oneill"}
  ]
}
```

## Design System

### Color Palette
```css
--primary-green: #1B5E20    /* Deep emerald for headers and primary elements */
--gold-accent: #FFC107      /* Celtic gold for accents and highlights */
--warm-white: #FAFAFA       /* Soft background color */
--pure-white: #FFFFFF       /* Card backgrounds */
--charcoal-text: #2E2E2E    /* Primary text color */
--gentle-red: #E53935       /* Error states */
```

### Typography
- **Headings**: Merriweather (serif) - Traditional, authoritative
- **Body**: Open Sans (sans-serif) - Clean, readable

### Spacing System
- Base unit: 24px
- Border radius: 12px
- Card padding: 2rem (desktop), 1.5rem (tablet), 1rem (mobile)

## Data Management

### Clan Database
The `clan_data.json` file contains 100+ Irish clans with authentic historical information:
- Meticulously researched clan data
- Historical accuracy prioritized
- Multiple data points per clan
- Consistent structure across all entries

### Data Fields
- `clan_name`: Display name of the clan
- `origin`: Geographic origin within Ireland
- `original_motto`: Motto in original language
- `motto_language`: Language of motto (Irish Gaelic, Latin, etc.)
- `english_translation`: English translation of motto
- `dynasty`: Historical dynasty affiliation
- `founding_era`: Period of clan establishment
- `chiefs_seat`: Principal castle or residence
- `surname_irish`: Irish Gaelic spelling of surname
- `principal_territory`: Historical territories controlled
- `notable_figures`: Array of important historical figures

## Features in Development

### Completed
✅ Comprehensive clan database with 100+ clans
✅ Search functionality with autocomplete
✅ Random clan discovery
✅ Responsive design
✅ Wikipedia API integration
✅ In-memory caching
✅ Error handling and loading states
✅ Keyboard shortcuts
✅ Celtic-inspired design system

### Planned Enhancements
- Enhanced coat of arms imagery system
- Celtic border patterns and decorative elements
- Historical timeline visualization
- Clan relationship mapping
- Export clan information (PDF, print)
- Share functionality
- Favorites/bookmarking system
- Advanced search filters (by region, dynasty, era)
- Interactive map of clan territories

## Performance Optimizations

### Caching Strategy
- Wikipedia API responses cached for 1 hour
- Reduces external API calls
- Improves response times

### Frontend Optimizations
- Debounced search input (300ms)
- Lazy image loading for coat of arms
- Minimized DOM manipulations
- Event delegation for dynamic elements
- Progressive enhancement approach

### Backend Optimizations
- Pre-built search index for fast lookups
- Single JSON file load at startup
- Efficient string matching algorithms

## Deployment

### Environment Variables
```bash
SESSION_SECRET=your_secret_key_here
```

### Production Considerations
- Use production WSGI server (Gunicorn, uWSGI)
- Enable HTTPS
- Configure reverse proxy (nginx, Apache)
- Set up proper error logging
- Implement rate limiting
- Enable gzip compression
- Use CDN for static assets

### Example Production Setup (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Accessibility
- Semantic HTML5 markup
- ARIA labels for interactive elements
- Keyboard navigation support
- Focus indicators
- Screen reader friendly
- High contrast mode compatible
- Print stylesheet included

## Contributing
This project welcomes contributions! Areas for contribution:
- Additional clan data and historical information
- UI/UX improvements
- Performance optimizations
- Bug fixes
- Documentation improvements
- Accessibility enhancements

## Credits

### Development
- **Original Concept**: Created on Replit with AI assistance
- **Clan Data**: Compiled from historical sources and ChatGPT research
- **Enhanced Development**: Claude Code

### Data Sources
- Wikipedia REST API
- Wikipedia Commons (coat of arms imagery)
- Historical Irish clan research

### Libraries & Frameworks
- Flask (BSD-3-Clause License)
- Bootstrap (MIT License)
- Font Awesome (Font Awesome Free License)
- Google Fonts (Open Font License)

## License
This project is for educational and heritage preservation purposes.

## Project History
- **Initial Development**: Created on Replit platform
- **Data Compilation**: ChatGPT assisted research of Irish clan history
- **Code Generation**: AI-assisted development (Replit Agent)
- **Enhancement Phase**: Taken over and enhanced with Claude Code
- **Current Status**: Active development and improvement

## Future Vision
The Irish Clans Heritage Explorer aims to become the premier web resource for exploring Irish clan heritage, combining historical accuracy with modern web technology to preserve and share Ireland's rich cultural legacy.

---

*Celebrating Irish heritage with respect and authenticity* 🍀
