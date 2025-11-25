# Irish Clans Heritage Explorer 🍀

A beautiful, modern web application for exploring Irish clan heritage, history, and genealogy.

![Version](https://img.shields.io/badge/version-2.0-green)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![Flask](https://img.shields.io/badge/flask-3.1+-lightgrey)

## Features

- **Search 100+ Irish Clans** - Comprehensive database with authentic historical information
- **Random Discovery** - Explore clans you've never heard of
- **Coat of Arms** - View authentic heraldic symbols from Wikipedia Commons
- **Rich History** - Detailed clan origins, mottos, dynasties, and notable figures
- **Beautiful Design** - Celtic-inspired color scheme with gold and emerald accents
- **Fully Responsive** - Optimized for desktop, tablet, and mobile devices

## Quick Start

### Prerequisites
- Python 3.11 or higher
- pip or uv package manager

### Installation

1. **Install dependencies**
   ```bash
   pip install flask requests werkzeug
   ```

2. **Run the application**
   ```bash
   python main.py
   ```

3. **Open your browser**
   ```
   http://localhost:5000
   ```

## Project Structure

```
Irish-Clans/
├── app.py                 # Flask application and API routes
├── clan_data.py          # Clan data loader with 100+ clans
├── clan_data.json        # Comprehensive clan database
├── main.py               # Application entry point
├── templates/
│   └── index.html        # Main application template
├── static/
│   ├── css/
│   │   └── style.css     # Celtic-inspired design system
│   └── js/
│       └── app.js        # Frontend application logic
├── CLAUDE.md             # Comprehensive project documentation
├── IMPROVEMENTS.md       # Detailed transformation summary
└── README.md             # This file
```

## Usage

### Search for Your Clan
1. Enter your family name in the search box
2. Select from autocomplete suggestions
3. View detailed clan information, coat of arms, and history

### Discover Random Clans
- Click "Discover Random Clan" to explore Irish heritage
- Learn about clans from all provinces of Ireland

### Features Available
- Clan origins and territories
- Mottos in original language (Irish Gaelic, Latin)
- Dynasty and founding era
- Notable historical figures
- Authentic coat of arms imagery

## Technology Stack

- **Backend**: Python + Flask
- **Frontend**: Vanilla JavaScript (ES6+)
- **Styling**: Bootstrap 5 + Custom CSS
- **Data**: JSON database + Wikipedia API
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Merriweather + Open Sans)

## Design Highlights

- **Rich Celtic Color Palette** - Emerald greens and Celtic gold
- **Sophisticated Gradients** - Multi-layered depth and texture
- **Parchment Backgrounds** - Historical document aesthetic
- **Custom Animations** - Smooth transitions and hover effects
- **Mobile-First** - Fully responsive design
- **Accessibility** - Keyboard navigation and ARIA support

## API Endpoints

### Get Clan Information
```
GET /api/clan/<clan_name>
```

### Get Random Clan
```
GET /api/clan/random
```

### Search Clans
```
GET /api/search?q=<query>
```

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Documentation

- **[CLAUDE.md](CLAUDE.md)** - Complete project documentation
- **[IMPROVEMENTS.md](IMPROVEMENTS.md)** - Transformation details
- **[replit.md](replit.md)** - Original Replit documentation

## Contributing

Contributions welcome! Areas for improvement:
- Additional coat of arms images
- More clan data
- UI/UX enhancements
- Performance optimizations
- Accessibility improvements

## Credits

- **Development**: Created on Replit, enhanced with Claude Code
- **Data**: Historical research with ChatGPT assistance
- **Images**: Wikipedia Commons
- **Libraries**: Flask, Bootstrap, Font Awesome, Google Fonts

## License

Educational and heritage preservation project.

---

## Screenshots

### Desktop View
- Clean, modern interface with Celtic design elements
- Rich gradients and sophisticated color palette
- Detailed clan information cards

### Mobile View
- Fully responsive layout
- Touch-optimized buttons
- Stacked search interface

---

## Next Steps

1. **Run the application** - `python main.py`
2. **Search your clan** - Enter your family name
3. **Explore the design** - Notice the Celtic-inspired details
4. **Read the docs** - Check out CLAUDE.md for full documentation

---

*Celebrating Irish heritage with respect and authenticity* 🍀

**Built with pride. Enhanced with care.**
