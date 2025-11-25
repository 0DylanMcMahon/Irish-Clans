# Overview

The Irish Heritage Explorer is a Flask-based web application that allows users to discover information about Irish clans and their ancestral heritage. The application provides clan-specific details including descriptions, origins, mottos, and coats of arms by fetching data from Wikipedia's API with a fallback to locally stored clan data.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Vanilla JavaScript with Bootstrap 5.3.2 for responsive UI components
- **Styling**: Custom CSS with CSS variables for theming, using Google Fonts (Merriweather and Open Sans)
- **User Interface**: Single-page application with search functionality, clan information display, and Irish heritage theming
- **Icons**: Font Awesome 6.4.0 for visual elements

## Backend Architecture
- **Framework**: Flask web framework with Python
- **Architecture Pattern**: Simple MVC structure with routes, templates, and data layer
- **API Design**: RESTful endpoint structure (`/api/clan/<clan_name>`) for clan information retrieval
- **Error Handling**: Comprehensive error handling with fallback mechanisms and user-friendly error messages
- **Middleware**: ProxyFix for handling proxy headers in deployment environments

## Data Strategy
- **Primary Data Source**: Wikipedia REST API for real-time clan information
- **Fallback System**: Local Python dictionary containing authentic Irish clan data as backup
- **Data Structure**: Standardized clan objects with name, description, origin, motto, coat of arms, and source attribution
- **Caching**: No explicit caching implemented, relies on external API availability

## Search and Discovery
- **Search Implementation**: JavaScript-based search with real-time input handling
- **Suggestion System**: Client-side search suggestions with debouncing
- **Random Discovery**: Feature for exploring random clans to encourage discovery

# External Dependencies

## Third-Party APIs
- **Wikipedia REST API**: Primary data source for clan information (`https://en.wikipedia.org/api/rest_v1/page/summary/`)
- **Wikipedia Search API**: Secondary search endpoint for finding relevant articles

## Frontend Libraries
- **Bootstrap 5.3.2**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for visual elements and user interface
- **Google Fonts**: Typography using Merriweather (serif) and Open Sans (sans-serif) font families

## Backend Dependencies
- **Flask**: Core web framework
- **Werkzeug**: WSGI utilities including ProxyFix middleware
- **Requests**: HTTP library for external API calls
- **Python Standard Library**: JSON, logging, and OS modules

## Hosting Considerations
- **Environment Variables**: Session secret configuration through environment variables
- **Proxy Support**: Built-in support for reverse proxy deployments
- **Static Assets**: CDN-hosted external libraries with local static file serving for custom assets