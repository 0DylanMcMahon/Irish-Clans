/**
 * Irish Heritage Explorer - Main Application JavaScript
 * Handles search functionality, clan display, and user interactions
 */

/**
 * Escape HTML to prevent XSS attacks
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

class IrishHeritageApp {
    constructor() {
        this.currentClan = null;
        this.searchTimeout = null;
        this.initializeApp();
    }

    /**
     * Initialize the application
     */
    initializeApp() {
        this.bindEvents();
        this.showWelcomeMessage();
        console.log('Irish Heritage Explorer initialized');
    }

    /**
     * Bind event listeners
     */
    bindEvents() {
        // Search functionality
        const searchBtn = document.getElementById('searchBtn');
        const searchInput = document.getElementById('searchInput');
        const randomBtn = document.getElementById('randomBtn');

        if (searchBtn) {
            searchBtn.addEventListener('click', () => this.handleSearch());
        }

        if (searchInput) {
            searchInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.handleSearch();
                }
            });

            searchInput.addEventListener('input', (e) => {
                this.handleSearchInput(e.target.value);
            });

            // Clear suggestions when clicking outside
            document.addEventListener('click', (e) => {
                if (!searchInput.contains(e.target)) {
                    this.clearSearchSuggestions();
                }
            });
        }

        if (randomBtn) {
            randomBtn.addEventListener('click', () => this.handleRandomClan());
        }
    }

    /**
     * Handle search input with debouncing
     */
    handleSearchInput(query) {
        // Clear previous timeout
        if (this.searchTimeout) {
            clearTimeout(this.searchTimeout);
        }

        // Clear suggestions if query is empty
        if (!query.trim()) {
            this.clearSearchSuggestions();
            return;
        }

        // Debounce search suggestions
        this.searchTimeout = setTimeout(() => {
            this.fetchSearchSuggestions(query);
        }, 300);
    }

    /**
     * Fetch search suggestions
     */
    async fetchSearchSuggestions(query) {
        try {
            const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
            const data = await response.json();

            if (response.ok && data.results) {
                this.displaySearchSuggestions(data.results);
            } else {
                this.clearSearchSuggestions();
            }
        } catch (error) {
            console.error('Error fetching search suggestions:', error);
            this.clearSearchSuggestions();
        }
    }

    /**
     * Display search suggestions
     */
    displaySearchSuggestions(suggestions) {
        const suggestionsContainer = document.getElementById('searchSuggestions');
        
        if (!suggestionsContainer || suggestions.length === 0) {
            this.clearSearchSuggestions();
            return;
        }

        const suggestionsList = suggestions.map(suggestion => 
            `<div class="suggestion-item" data-clan-key="${escapeHtml(suggestion.key)}" data-clan-name="${escapeHtml(suggestion.name)}">
                <i class="fas fa-shield-alt text-gold me-2"></i>
                ${escapeHtml(suggestion.name)}
            </div>`
        ).join('');

        suggestionsContainer.innerHTML = suggestionsList;
        
        // Add click event listeners to suggestions
        suggestionsContainer.querySelectorAll('.suggestion-item').forEach(item => {
            item.addEventListener('click', () => {
                const clanKey = item.dataset.clanKey;
                const clanName = item.dataset.clanName;
                this.selectSuggestion(clanKey, clanName);
            });
        });
        
        suggestionsContainer.classList.add('slide-in');
    }

    /**
     * Clear search suggestions
     */
    clearSearchSuggestions() {
        const suggestionsContainer = document.getElementById('searchSuggestions');
        if (suggestionsContainer) {
            suggestionsContainer.innerHTML = '';
        }
    }

    /**
     * Handle suggestion selection
     */
    selectSuggestion(clanKey, clanName) {
        const searchInput = document.getElementById('searchInput');
        if (searchInput) {
            searchInput.value = clanName;
        }
        this.clearSearchSuggestions();
        this.searchClan(clanKey);
    }

    /**
     * Handle search button click
     */
    handleSearch() {
        const searchInput = document.getElementById('searchInput');
        const query = searchInput?.value?.trim();

        if (!query) {
            this.showError('Please enter a clan name to search.');
            return;
        }

        this.searchClan(query);
    }

    /**
     * Handle random clan discovery
     */
    async handleRandomClan() {
        this.showLoading();

        try {
            const response = await fetch('/api/clan/random');
            const data = await response.json();

            if (response.ok) {
                this.displayClanInfo(data);
            } else {
                this.showError(data.message || 'Unable to fetch random clan information.');
            }
        } catch (error) {
            console.error('Error fetching random clan:', error);
            this.showError('Network error occurred. Please check your connection and try again.');
        }
    }

    /**
     * Search for a specific clan
     */
    async searchClan(clanName) {
        this.showLoading();

        try {
            const response = await fetch(`/api/clan/${encodeURIComponent(clanName)}`);
            const data = await response.json();

            if (response.ok) {
                this.displayClanInfo(data);
            } else {
                this.showError(data.message || `No information found for clan "${clanName}".`);
            }
        } catch (error) {
            console.error('Error searching clan:', error);
            this.showError('Network error occurred. Please check your connection and try again.');
        }
    }

    /**
     * Display clan information
     */
    displayClanInfo(clanData) {
        this.currentClan = clanData;
        
        // Update DOM elements
        this.updateElement('clanName', clanData.name);
        this.updateElement('clanOrigin', clanData.origin || 'Origin information not available');
        this.updateMotto(clanData.motto);
        this.updateElement('clanDescription', clanData.description || 'Description not available');
        this.updateElement('clanSource', this.formatSource(clanData.source));
        
        // Update additional clan information
        this.updateElement('clanDynasty', clanData.dynasty || 'Dynasty information not available');
        this.updateElement('clanFoundingEra', clanData.founding_era || 'Founding era not available');
        this.updateElement('clanChiefsSeat', clanData.chiefs_seat || 'Chiefs seat information not available');
        this.updateElement('clanSurnameIrish', clanData.surname_irish || 'Irish surname not available');
        this.updateElement('clanPrincipalTerritory', clanData.principal_territory || 'Territory information not available');
        this.updateNotableFigures(clanData.notable_figures);

        // Update coat of arms with error handling
        this.updateCoatOfArms(clanData);

        // Update Wikipedia link
        const wikipediaLink = document.getElementById('wikipediaLink');
        if (wikipediaLink) {
            if (clanData.wikipedia_url) {
                wikipediaLink.href = clanData.wikipedia_url;
                wikipediaLink.style.display = 'inline-block';
            } else {
                wikipediaLink.style.display = 'none';
            }
        }

        this.showClanDisplay();
        this.scrollToClanInfo();
    }

    /**
     * Update text content of an element
     */
    updateElement(elementId, content) {
        const element = document.getElementById(elementId);
        if (element) {
            element.textContent = content;
        }
    }

    /**
     * Update motto with original language and translation
     */
    updateMotto(motto) {
        const mottoElement = document.getElementById('clanMotto');
        if (!mottoElement) return;

        if (typeof motto === 'object' && motto.original) {
            mottoElement.innerHTML = `
                <span class="motto-original">"${motto.original}"</span>
                <small class="motto-language text-muted">(${motto.language})</small>
                <span class="motto-translation">${motto.translation}</span>
            `;
        } else {
            mottoElement.textContent = motto || 'Motto not available';
        }
    }

    /**
     * Format source information
     */
    formatSource(source) {
        switch (source) {
            case 'wikipedia':
                return 'Wikipedia';
            case 'fallback':
                return 'Irish Heritage Database';
            case 'comprehensive_database':
                return 'Comprehensive Irish Clans Database';
            default:
                return 'Heritage Database';
        }
    }

    /**
     * Update coat of arms with improved error handling and loading states
     */
    updateCoatOfArms(clanData) {
        const coatOfArms = document.getElementById('clanCoatOfArms');
        const coatOfArmsContainer = document.getElementById('coatOfArmsContainer');

        console.log('=== Coat of Arms Debug ===');
        console.log('Container found:', !!coatOfArmsContainer);
        console.log('Image element found:', !!coatOfArms);
        console.log('Coat of arms URL:', clanData.coat_of_arms);
        console.log('Clan name:', clanData.name);

        if (!coatOfArms) {
            console.error('Coat of arms image element not found!');
            return;
        }

        const imageUrl = clanData.coat_of_arms;

        if (imageUrl && imageUrl.trim() !== '') {
            // Use our proxy endpoint to bypass CORS and referrer issues
            const proxyUrl = `/api/image-proxy?url=${encodeURIComponent(imageUrl)}`;
            console.log('Attempting to load image through proxy:', proxyUrl);

            coatOfArms.src = proxyUrl;
            coatOfArms.alt = `${clanData.name} Coat of Arms`;
            coatOfArms.classList.remove('error');

            // Add load handlers
            coatOfArms.onload = () => {
                console.log('✓ Successfully loaded coat of arms for', clanData.name);
                if (coatOfArmsContainer) {
                    coatOfArmsContainer.classList.remove('loading', 'error');
                }
            };

            coatOfArms.onerror = () => {
                console.error('✗ Failed to load coat of arms for', clanData.name, '- URL:', imageUrl);
                this.setDefaultCoatOfArms(coatOfArms, clanData.name, coatOfArmsContainer);
            };
        } else {
            console.log('No coat of arms URL provided, using default');
            this.setDefaultCoatOfArms(coatOfArms, clanData.name, coatOfArmsContainer);
        }
    }
    
    /**
     * Set default coat of arms with error state
     */
    setDefaultCoatOfArms(imgElement, clanName, container) {
        imgElement.src = this.getDefaultCoatOfArms();
        imgElement.alt = `Default Irish coat of arms (${clanName} coat of arms not available)`;
        imgElement.classList.add('error');
        if (container) {
            container.classList.remove('loading');
            container.classList.add('error');
        }
    }
    
    /**
     * Update notable figures list
     */
    updateNotableFigures(notableFigures) {
        const figuresElement = document.getElementById('clanNotableFigures');
        if (!figuresElement) return;
        
        if (notableFigures && notableFigures.length > 0) {
            const figuresList = notableFigures.map(figure => `<li>${figure}</li>`).join('');
            figuresElement.innerHTML = `<ul class="list-unstyled">${figuresList}</ul>`;
        } else {
            figuresElement.textContent = 'Notable figures information not available';
        }
    }
    
    /**
     * Get default coat of arms SVG
     */
    getDefaultCoatOfArms() {
        return 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgdmlld0JveD0iMCAwIDIwMCAyMDAiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxyZWN0IHdpZHRoPSIyMDAiIGhlaWdodD0iMjAwIiBmaWxsPSIjMUU1RTIwIi8+CjxwYXRoIGQ9Ik0xMDAgNTBMMTUwIDEwMEgxMDBIMTAwTDUwIDEwMEwxMDAgNTBaIiBmaWxsPSIjRkZDMTA3Ii8+CjxjaXJjbGUgY3g9IjEwMCIgY3k9IjEzMCIgcj0iMjAiIGZpbGw9IiNGRkMxMDciLz4KPHN2Zz4K';
    }

    /**
     * Show loading state
     */
    showLoading() {
        this.hideAllStates();
        const loadingState = document.getElementById('loadingState');
        if (loadingState) {
            loadingState.style.display = 'block';
        }
    }

    /**
     * Show error state
     */
    showError(message) {
        this.hideAllStates();
        const errorState = document.getElementById('errorState');
        const errorMessage = document.getElementById('errorMessage');
        
        if (errorState && errorMessage) {
            errorMessage.textContent = message;
            errorState.style.display = 'block';
            errorState.classList.add('fade-in');
        }
    }

    /**
     * Show clan display
     */
    showClanDisplay() {
        this.hideAllStates();
        const clanDisplay = document.getElementById('clanDisplay');
        if (clanDisplay) {
            clanDisplay.style.display = 'block';
            clanDisplay.classList.add('fade-in');
        }
    }

    /**
     * Show welcome message
     */
    showWelcomeMessage() {
        this.hideAllStates();
        const welcomeMessage = document.getElementById('welcomeMessage');
        if (welcomeMessage) {
            welcomeMessage.style.display = 'block';
            welcomeMessage.classList.add('fade-in');
        }
    }

    /**
     * Hide all display states
     */
    hideAllStates() {
        const states = ['loadingState', 'errorState', 'clanDisplay', 'welcomeMessage'];
        states.forEach(stateId => {
            const element = document.getElementById(stateId);
            if (element) {
                element.style.display = 'none';
                element.classList.remove('fade-in', 'slide-in');
            }
        });
    }

    /**
     * Scroll to clan information section
     */
    scrollToClanInfo() {
        const clanDisplay = document.getElementById('clanDisplay');
        if (clanDisplay) {
            setTimeout(() => {
                clanDisplay.scrollIntoView({ 
                    behavior: 'smooth', 
                    block: 'start' 
                });
            }, 100);
        }
    }

    /**
     * Handle keyboard shortcuts
     */
    handleKeyboardShortcuts(event) {
        // Ctrl/Cmd + K to focus search
        if ((event.ctrlKey || event.metaKey) && event.key === 'k') {
            event.preventDefault();
            const searchInput = document.getElementById('searchInput');
            if (searchInput) {
                searchInput.focus();
            }
        }
        
        // Escape to clear search
        if (event.key === 'Escape') {
            this.clearSearchSuggestions();
            const searchInput = document.getElementById('searchInput');
            if (searchInput) {
                searchInput.blur();
            }
        }
    }

    /**
     * Get current clan data for sharing
     */
    getCurrentClanData() {
        return this.currentClan;
    }
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.app = new IrishHeritageApp();
    
    // Add keyboard shortcuts
    document.addEventListener('keydown', (event) => {
        window.app.handleKeyboardShortcuts(event);
    });
});

// Handle page visibility changes to manage API calls
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        // Clear any pending timeouts when page becomes hidden
        if (window.app && window.app.searchTimeout) {
            clearTimeout(window.app.searchTimeout);
        }
    }
});

// Error handling for uncaught errors
window.addEventListener('error', (event) => {
    console.error('Uncaught error:', event.error);
    if (window.app) {
        window.app.showError('An unexpected error occurred. Please refresh the page and try again.');
    }
});

// Handle network status changes
window.addEventListener('online', () => {
    console.log('Network connection restored');
});

window.addEventListener('offline', () => {
    console.log('Network connection lost');
    if (window.app) {
        window.app.showError('Network connection lost. Please check your internet connection.');
    }
});
