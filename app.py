import os
import logging
import requests
import json
import time
from flask import Flask, render_template, jsonify, request, Response
from werkzeug.middleware.proxy_fix import ProxyFix
from clan_data import clan_loader

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "irish_heritage_secret_key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Wikipedia API configuration
WIKIPEDIA_API_URL = "https://en.wikipedia.org/api/rest_v1/page/summary/"
WIKIPEDIA_SEARCH_URL = "https://en.wikipedia.org/w/api.php"
WIKIPEDIA_COMMONS_API = "https://commons.wikimedia.org/w/api.php"

# Simple in-memory cache for Wikipedia API responses
wikipedia_cache = {}
CACHE_DURATION = 3600  # 1 hour in seconds

def get_cached_or_fetch(url, params=None, timeout=5):
    """Get data from cache or fetch from API with caching"""
    cache_key = f"{url}_{str(params) if params else ''}"
    current_time = time.time()
    
    # Check if we have a cached response that's still valid
    if cache_key in wikipedia_cache:
        cached_data, cache_time = wikipedia_cache[cache_key]
        if current_time - cache_time < CACHE_DURATION:
            logging.debug(f"Using cached data for {cache_key}")
            return cached_data
    
    # Fetch new data
    try:
        if params:
            response = requests.get(url, params=params, timeout=timeout)
        else:
            response = requests.get(url, timeout=timeout)
        
        if response.status_code == 200:
            data = response.json()
            wikipedia_cache[cache_key] = (data, current_time)
            logging.debug(f"Cached new data for {cache_key}")
            return data
        else:
            logging.warning(f"API request failed with status {response.status_code}")
            return None
    except Exception as e:
        logging.warning(f"API request failed: {str(e)}")
        return None

@app.route('/')
def index():
    """Main page route"""
    return render_template('index.html')

@app.route('/api/clan/<clan_name>')
def get_clan_info(clan_name):
    """Get clan information from fallback data first, then Wikipedia as enhancement"""
    try:
        # First try fallback data to ensure authentic Irish clan information
        fallback_data = get_fallback_clan_data(clan_name)
        if fallback_data:
            # Try to get coat of arms from Wikipedia Commons
            if not fallback_data.get('coat_of_arms'):
                coat_of_arms_url = search_wikipedia_commons_for_coat_of_arms(clan_name)
                if coat_of_arms_url:
                    fallback_data['coat_of_arms'] = coat_of_arms_url
            return jsonify(fallback_data)
        
        # Only try Wikipedia if not in our curated Irish clan data
        wikipedia_data = fetch_from_wikipedia(clan_name)
        if wikipedia_data and is_valid_irish_clan_data(wikipedia_data):
            return jsonify(wikipedia_data)
        
        # If no valid data found
        return jsonify({
            'error': 'Clan not found',
            'message': f'No information found for clan "{clan_name}". Please try a different spelling or explore other clans.'
        }), 404
        
    except Exception as e:
        logging.error(f"Error fetching clan data for {clan_name}: {str(e)}")
        return jsonify({
            'error': 'Service unavailable',
            'message': 'Unable to fetch clan information at the moment. Please try again later.'
        }), 500

@app.route('/api/clan/random')
def get_random_clan():
    """Get a random clan from fallback data"""
    try:
        random_clan = clan_loader.get_random_clan()
        if random_clan:
            return jsonify(random_clan)
        else:
            return jsonify({
                'error': 'No clans available',
                'message': 'No clan data is currently available.'
            }), 500
    except Exception as e:
        logging.error(f"Error getting random clan: {str(e)}")
        return jsonify({
            'error': 'Service unavailable',
            'message': 'Unable to fetch random clan at the moment.'
        }), 500

@app.route('/api/search')
def search_clans():
    """Search for clans by name"""
    query = request.args.get('q', '').strip()
    if not query:
        return jsonify({'error': 'No search query provided'}), 400

    try:
        # Search using the new clan loader
        results = clan_loader.search_clans(query, limit=10)
        return jsonify({'results': results})

    except Exception as e:
        logging.error(f"Error searching clans: {str(e)}")
        return jsonify({
            'error': 'Search unavailable',
            'message': 'Unable to search clans at the moment.'
        }), 500

@app.route('/api/image-proxy')
def image_proxy():
    """Proxy images from Wikipedia Commons to bypass CORS and referrer issues"""
    image_url = request.args.get('url', '').strip()

    if not image_url:
        return jsonify({'error': 'No image URL provided'}), 400

    # Only allow Wikipedia/Wikimedia URLs for security
    if not ('wikipedia.org' in image_url or 'wikimedia.org' in image_url):
        return jsonify({'error': 'Invalid image source'}), 400

    try:
        # Fetch the image with proper headers
        headers = {
            'User-Agent': 'IrishClansHeritageExplorer/2.0 (Educational Project)',
            'Referer': 'https://en.wikipedia.org/'
        }

        response = requests.get(image_url, headers=headers, timeout=10, stream=True)

        if response.status_code == 200:
            # Get content type from response
            content_type = response.headers.get('Content-Type', 'image/png')

            # Stream the image back to the client
            return Response(
                response.content,
                content_type=content_type,
                headers={
                    'Cache-Control': 'public, max-age=86400',  # Cache for 24 hours
                    'Access-Control-Allow-Origin': '*'
                }
            )
        else:
            logging.warning(f"Failed to fetch image: {image_url} - Status: {response.status_code}")
            return jsonify({'error': 'Image not found'}), 404

    except Exception as e:
        logging.error(f"Error proxying image {image_url}: {str(e)}")
        return jsonify({'error': 'Failed to load image'}), 500

def search_wikipedia_commons_for_coat_of_arms(clan_name):
    """Search Wikipedia Commons for clan coat of arms images"""
    try:
        # Search terms for coat of arms
        search_terms = [
            f"{clan_name} arms",
            f"{clan_name} coat of arms", 
            f"{clan_name} heraldry",
            f"{clan_name} crest"
        ]
        
        for search_term in search_terms:
            # Search Wikipedia Commons
            search_params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': search_term,
                'srnamespace': 6,  # File namespace
                'srlimit': 3
            }
            
            search_data = get_cached_or_fetch(WIKIPEDIA_COMMONS_API, search_params, timeout=5)
            
            if search_data and search_data.get('query', {}).get('search'):
                for result in search_data['query']['search']:
                    filename = result['title']
                    if any(ext in filename.lower() for ext in ['.svg', '.png', '.jpg']):
                        # Generate the Commons file URL
                        file_title = filename.replace('File:', '').replace(' ', '_')
                        commons_url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{file_title}?width=200"
                        logging.info(f"Found coat of arms for {clan_name}: {commons_url}")
                        return commons_url
        
        logging.info(f"No coat of arms found for {clan_name}")
        return None
        
    except Exception as e:
        logging.warning(f"Error searching for coat of arms for {clan_name}: {str(e)}")
        return None

def fetch_from_wikipedia(clan_name):
    """Fetch clan information from Wikipedia API"""
    try:
        # Format clan name for Wikipedia search
        search_terms = [
            f"Clan {clan_name}",
            f"{clan_name} clan",
            f"{clan_name} family",
            clan_name
        ]
        
        for search_term in search_terms:
            # First, search for the page
            search_params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': search_term,
                'srlimit': 1
            }
            
            search_data = get_cached_or_fetch(WIKIPEDIA_SEARCH_URL, search_params, timeout=5)
            
            if search_data and search_data.get('query', {}).get('search'):
                page_title = search_data['query']['search'][0]['title']
                
                # Get page summary
                summary_url = f"{WIKIPEDIA_API_URL}{page_title.replace(' ', '_')}"
                summary_data = get_cached_or_fetch(summary_url, timeout=5)
                
                if summary_data:
                    
                    # Extract relevant information
                    return {
                        'name': page_title,
                        'description': summary_data.get('extract', ''),
                        'origin': extract_origin_from_text(summary_data.get('extract', '')),
                        'motto': extract_motto_from_text(summary_data.get('extract', '')),
                        'coat_of_arms': summary_data.get('thumbnail', {}).get('source', ''),
                        'wikipedia_url': summary_data.get('content_urls', {}).get('desktop', {}).get('page', ''),
                        'source': 'wikipedia'
                    }
        
        return None
        
    except Exception as e:
        logging.warning(f"Wikipedia API error for {clan_name}: {str(e)}")
        return None

def extract_origin_from_text(text):
    """Extract origin information from Wikipedia text"""
    # Simple extraction logic for origin
    origin_keywords = ['originated', 'from', 'county', 'ireland', 'scotland', 'region']
    sentences = text.split('.')
    
    for sentence in sentences:
        if any(keyword in sentence.lower() for keyword in origin_keywords):
            return sentence.strip()
    
    return "Origin information not available"

def extract_motto_from_text(text):
    """Extract motto information from Wikipedia text"""
    # Simple extraction logic for motto
    if 'motto' in text.lower():
        sentences = text.split('.')
        for sentence in sentences:
            if 'motto' in sentence.lower():
                return sentence.strip()
    
    return "Motto not available"

def get_fallback_clan_data(clan_name):
    """Get clan data from fallback dataset with strict matching"""
    return clan_loader.get_clan_by_name(clan_name)

def is_valid_irish_clan_data(data):
    """Validate that Wikipedia data is about an Irish clan, not other topics"""
    if not data or not isinstance(data, dict):
        return False
    
    description = (data.get('description', '') + ' ' + data.get('extract', '')).lower()
    
    # Check for Irish clan indicators
    irish_indicators = [
        'irish clan', 'clan', 'ireland', 'irish family', 'gaelic', 
        'county cork', 'county clare', 'county kerry', 'munster', 
        'connacht', 'ulster', 'leinster', 'celtic', 'chieftain'
    ]
    
    # Check for non-clan indicators (like WWE, business, etc.)
    non_clan_indicators = [
        'wwe', 'wrestling', 'vince mcmahon', 'business', 'company',
        'corporation', 'ceo', 'entertainment', 'sports entertainment'
    ]
    
    has_irish_content = any(indicator in description for indicator in irish_indicators)
    has_non_clan_content = any(indicator in description for indicator in non_clan_indicators)
    
    return has_irish_content and not has_non_clan_content

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)