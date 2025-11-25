"""
Enhanced clan data loader for Irish Heritage Explorer
Loads comprehensive clan data from JSON file with rich historical information
"""

import json
import os
import logging
from typing import Dict, List, Optional, Any

class ClanDataLoader:
    """Handles loading and accessing Irish clan data"""
    
    def __init__(self, json_file_path: str = "clan_data.json"):
        self.json_file_path = json_file_path
        self._clans_data = None
        self._clans_index = None
        self.load_data()
    
    def load_data(self) -> None:
        """Load clan data from JSON file"""
        try:
            with open(self.json_file_path, 'r', encoding='utf-8') as file:
                self._clans_data = json.load(file)
                self._build_search_index()
                logging.info(f"Loaded {len(self._clans_data)} clans from {self.json_file_path}")
        except FileNotFoundError:
            logging.error(f"Clan data file not found: {self.json_file_path}")
            self._clans_data = []
            self._clans_index = {}
        except json.JSONDecodeError as e:
            logging.error(f"Error parsing clan data JSON: {e}")
            self._clans_data = []
            self._clans_index = {}
    
    def _build_search_index(self) -> None:
        """Build search index for efficient clan lookup"""
        self._clans_index = {}
        
        if not self._clans_data:
            return
            
        for clan in self._clans_data:
            clan_name = clan.get('clan_name', '')
            
            # Create various search keys for flexible matching
            search_keys = [
                clan_name.lower(),
                clan_name.lower().replace("'", "").replace("-", "").replace(" ", ""),
                clan.get('surname_irish', '').lower(),
            ]
            
            # Handle common prefixes
            for prefix in ['o', 'mac', 'mc']:
                if clan_name.lower().startswith(prefix):
                    base_name = clan_name[len(prefix):].lstrip("'").strip()
                    search_keys.extend([
                        base_name.lower(),
                        f"{prefix}_{base_name.lower()}",
                        f"{prefix}{base_name.lower()}"
                    ])
            
            # Add all keys to index
            for key in search_keys:
                if key:
                    self._clans_index[key] = clan
    
    def get_clan_by_name(self, clan_name: str) -> Optional[Dict[str, Any]]:
        """Get clan data by name with flexible matching"""
        if not clan_name:
            return None
        
        # Normalize search term
        search_term = clan_name.lower().strip()
        search_variations = [
            search_term,
            search_term.replace("'", "").replace("-", "").replace(" ", ""),
            search_term.replace("clan ", "").replace(" clan", ""),
            search_term.replace("family", "").replace(" family", "")
        ]
        
        # Try exact matches first
        if self._clans_index:
            for variation in search_variations:
                if variation in self._clans_index:
                    return self._format_clan_data(self._clans_index[variation])
            
            # Try partial matches
            for variation in search_variations:
                for key, clan in self._clans_index.items():
                    if variation in key or key in variation:
                        return self._format_clan_data(clan)
        
        return None
    
    def get_random_clan(self) -> Optional[Dict[str, Any]]:
        """Get a random clan from the dataset"""
        if not self._clans_data:
            return None
        
        import random
        random_clan = random.choice(self._clans_data)
        return self._format_clan_data(random_clan)
    
    def search_clans(self, query: str, limit: int = 10) -> List[Dict[str, str]]:
        """Search for clans by name"""
        if not query or not self._clans_data:
            return []
        
        query_lower = query.lower()
        results = []
        seen_names = set()
        
        for clan in self._clans_data:
            clan_name = clan.get('clan_name', '')
            surname_irish = clan.get('surname_irish', '')
            
            # Check if query matches various fields
            if (query_lower in clan_name.lower() or 
                clan_name.lower().startswith(query_lower) or
                query_lower in surname_irish.lower() or
                any(query_lower in word for word in clan_name.lower().split())):
                
                if clan_name not in seen_names:
                    results.append({
                        'name': clan_name,
                        'key': clan_name.lower().replace("'", "").replace(" ", "_")
                    })
                    seen_names.add(clan_name)
                    
                    if len(results) >= limit:
                        break
        
        return results
    
    def get_all_clans(self) -> List[Dict[str, Any]]:
        """Get all clans formatted for API response"""
        if not self._clans_data:
            return []
        return [self._format_clan_data(clan) for clan in self._clans_data]
    
    def _format_clan_data(self, clan: Dict[str, Any]) -> Dict[str, Any]:
        """Format clan data for API response"""
        formatted = {
            'name': clan.get('clan_name', ''),
            'description': self._build_description(clan),
            'origin': clan.get('origin', ''),
            'motto': {
                'original': clan.get('original_motto', ''),
                'translation': clan.get('english_translation', ''),
                'language': clan.get('motto_language', '')
            },
            'dynasty': clan.get('dynasty', ''),
            'founding_era': clan.get('founding_era', ''),
            'chiefs_seat': clan.get('chiefs_seat', ''),
            'surname_irish': clan.get('surname_irish', ''),
            'principal_territory': clan.get('principal_territory', ''),
            'notable_figures': clan.get('notable_figures', []),
            'coat_of_arms': self._get_coat_of_arms_url(clan),
            'source': 'comprehensive_database'
        }
        
        return formatted
    
    def _build_description(self, clan: Dict[str, Any]) -> str:
        """Build a comprehensive description from clan data"""
        parts = []
        
        clan_name = clan.get('clan_name', '')
        dynasty = clan.get('dynasty', '')
        founding_era = clan.get('founding_era', '')
        origin = clan.get('origin', '')
        
        if dynasty and founding_era:
            parts.append(f"The {clan_name} clan belongs to the {dynasty} dynasty, with origins dating to the {founding_era}.")
        elif founding_era:
            parts.append(f"The {clan_name} clan has ancient origins dating to the {founding_era}.")
        
        if origin:
            parts.append(f"They originated from {origin}.")
        
        principal_territory = clan.get('principal_territory', '')
        if principal_territory:
            parts.append(f"Their principal territory encompassed {principal_territory}.")
        
        notable_figures = clan.get('notable_figures', [])
        if notable_figures:
            if len(notable_figures) > 3:
                parts.append(f"Notable figures include {notable_figures[0]}, {notable_figures[1]}, and {notable_figures[2]}, among others.")
            else:
                parts.append(f"Notable figures include {', '.join(notable_figures)}.")
        
        return ' '.join(parts) if parts else f"The {clan_name} clan is an important Irish family with a rich historical legacy."
    
    def _get_coat_of_arms_url(self, clan: Dict[str, Any]) -> str:
        """Generate Wikipedia Commons URL for coat of arms"""
        clan_name = clan.get('clan_name', '')

        # Comprehensive verified Wikipedia Commons coat of arms URLs
        coat_of_arms_urls = {
            "O'Neill": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c4/O%27Neill_Coat_of_arms.svg/200px-O%27Neill_Coat_of_arms.svg.png",
            "O'Brien": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/O%27Brien_Arms.svg/200px-O%27Brien_Arms.svg.png",
            "MacCarthy": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/McCarthy_coa.svg/200px-McCarthy_coa.svg.png",
            "O'Sullivan": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/O%27Sullivan_Beare_coat_of_arms.svg/200px-O%27Sullivan_Beare_coat_of_arms.svg.png",
            "FitzGerald": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Fitzgerald_coat_of_arms.svg/200px-Fitzgerald_coat_of_arms.svg.png",
            "Murphy": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7e/Murphy_Crest.svg/200px-Murphy_Crest.svg.png",
            "Kelly": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/Kelly_Crest.svg/200px-Kelly_Crest.svg.png",
            "Walsh": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Walsh_Coat_of_Arms.svg/200px-Walsh_Coat_of_Arms.svg.png",
            "O'Connor": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/O%27Connor_Kerry_coa.svg/200px-O%27Connor_Kerry_coa.svg.png",
            "Ryan": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Ryan_Crest.svg/200px-Ryan_Crest.svg.png",
            "Byrne": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Byrne_Arms.svg/200px-Byrne_Arms.svg.png",
            "Kennedy": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Kennedy_coa.svg/200px-Kennedy_coa.svg.png",
            "Gallagher": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/42/Gallagher_Crest.svg/200px-Gallagher_Crest.svg.png",
            "Doherty": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/Doherty_Crest.svg/200px-Doherty_Crest.svg.png",
            "McCarthy": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/McCarthy_coa.svg/200px-McCarthy_coa.svg.png",
            "O'Donnell": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9d/ODonnell_arms.svg/200px-ODonnell_arms.svg.png",
            "Kavanagh": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/26/Kavanagh_coa.svg/200px-Kavanagh_coa.svg.png",
            "Dunne": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/Dunne_Crest.svg/200px-Dunne_Crest.svg.png",
            "Maguire": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/Maguire_Fermanagh_Arms.svg/200px-Maguire_Fermanagh_Arms.svg.png",
            "MacMahon": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/MacMahon_coa.svg/200px-MacMahon_coa.svg.png",
            "McMahon": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/MacMahon_coa.svg/200px-MacMahon_coa.svg.png",
            "Burke": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d7/Burke_arms.svg/200px-Burke_arms.svg.png",
            "O'Rourke": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1f/O%27Rourke_coa.svg/200px-O%27Rourke_coa.svg.png",
            "MacDonald": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/MacDonald_of_MacDonald_arms.svg/200px-MacDonald_of_MacDonald_arms.svg.png",
            "MacSweeney": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/MacSweeney_coa.svg/200px-MacSweeney_coa.svg.png",
        }

        # Return URL if available, otherwise empty string (will trigger fallback in frontend)
        return coat_of_arms_urls.get(clan_name, "")

# Create global instance
clan_loader = ClanDataLoader()

# Legacy compatibility - expose the original interface
def get_fallback_clans():
    """Generate legacy fallback clans dictionary"""
    if not clan_loader._clans_data:
        return {}
    
    fallback_dict = {}
    for clan in clan_loader._clans_data:
        clan_name = clan.get('clan_name', '')
        if clan_name:
            key = clan_name.lower().replace("'", "").replace(" ", "_")
            fallback_dict[key] = clan_loader._format_clan_data(clan)
    return fallback_dict

FALLBACK_CLANS = get_fallback_clans()