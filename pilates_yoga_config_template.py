# Configuration for Pilates & Yoga Studio Scraper for Singapore
# This script searches for all pilates and yoga studios across Singapore with comprehensive coverage

# Google Maps API Configuration
# IMPORTANT: Replace with your own API key
GOOGLE_MAPS_API_KEY = "YOUR_API_KEY_HERE"

# Singapore bounding box coordinates (approximate)
SINGAPORE_BOUNDS = {
    'north': 1.4708,
    'south': 1.2494,
    'east': 104.0245,
    'west': 103.6058
}

# COMPREHENSIVE search locations across Singapore - includes previously missing areas
SINGAPORE_SEARCH_LOCATIONS = [
    # General search
    "Singapore",
    
    # Central Region (Enhanced)
    "Orchard Road, Singapore",
    "Marina Bay, Singapore",
    "Chinatown, Singapore",
    "Little India, Singapore",
    "Kampong Glam, Singapore",
    "Raffles Place, Singapore",
    "City Hall, Singapore",
    "Clarke Quay, Singapore",
    "Rochor, Singapore",
    "Farrer Park, Singapore",
    "Novena, Singapore",
    "Bishan, Singapore",
    "Toa Payoh, Singapore",
    "Serangoon, Singapore",
    "Queenstown, Singapore",
    "Redhill, Singapore",
    "Tiong Bahru, Singapore",
    "Outram, Singapore",
    "Bukit Merah, Singapore",
    "Kallang, Singapore",
    "Boon Keng, Singapore",
    "Potong Pasir, Singapore",
    "MacPherson, Singapore",
    "Mountbatten, Singapore",
    "Lavender, Singapore",
    "Bugis, Singapore",
    "Dhoby Ghaut, Singapore",
    "Somerset, Singapore",
    
    # East Region (Enhanced)
    "Tampines, Singapore",
    "Tampines North, Singapore",
    "Bedok, Singapore",
    "Pasir Ris, Singapore",
    "Changi, Singapore",
    "Changi Village, Singapore",
    "Changi Business Park, Singapore",
    "Tanah Merah, Singapore",
    "Geylang, Singapore",
    "Aljunied, Singapore",
    "Eunos, Singapore",
    "Kembangan, Singapore",
    "Simei, Singapore",
    "Expo, Singapore",
    "Paya Lebar, Singapore",
    "Dakota, Singapore",
    "Katong, Singapore",
    "Marine Parade, Singapore",
    "Bedok Reservoir, Singapore",
    "Loyang, Singapore",
    "Pasir Ris Park, Singapore",
    
    # North Region (Enhanced)
    "Woodlands, Singapore",
    "Sembawang, Singapore",
    "Yishun, Singapore",
    "Ang Mo Kio, Singapore",
    "Admiralty, Singapore",
    "Marsiling, Singapore",
    "Kranji, Singapore",
    
    # North-East Region (Enhanced)
    "Hougang, Singapore",
    "Punggol, Singapore",
    "Punggol North, Singapore",
    "Sengkang, Singapore",
    "Seletar, Singapore",
    
    # West Region (Enhanced)
    "Jurong East, Singapore",
    "Jurong West, Singapore",
    "Bukit Batok, Singapore",
    "Bukit Panjang, Singapore",
    "Choa Chu Kang, Singapore",
    "Clementi, Singapore",
    "Tuas, Singapore",
    "Pioneer, Singapore",
    "Gul Circle, Singapore",
    "Boon Lay, Singapore",
    "Lakeside, Singapore",
    "Chinese Garden, Singapore",
    "Dover, Singapore",
    "Buona Vista, Singapore",
    
    # Islands
    "Sentosa, Singapore",
]

# Top 3 most effective Pilates search keywords
PILATES_KEYWORDS = [
    "pilates studio singapore",
    "reformer pilates singapore",
    "pilates singapore",
]

# Top 3 most effective Yoga search keywords
YOGA_KEYWORDS = [
    "yoga studio singapore",
    "hot yoga singapore",
    "yoga singapore",
]

# Combined keywords - removed to reduce searches
COMBINED_KEYWORDS = []

# Top 10 most popular Pilates & Yoga Studio Brands in Singapore
BRAND_SEARCHES = {
    "Pure Yoga": {
        "keywords": ["Pure Yoga singapore"],
        "color": "#4ECDC4",
        "description": "Leading yoga studio chain"
    },
    "Core Collective": {
        "keywords": ["Core Collective singapore"],
        "color": "#FF6B6B",
        "description": "Premium fitness & pilates studio"
    },
    "TruYoga": {
        "keywords": ["TruYoga singapore"],
        "color": "#95E1D3",
        "description": "Hot yoga specialist"
    },
    "Studio Pilates": {
        "keywords": ["Studio Pilates singapore"],
        "color": "#F08A5D",
        "description": "International pilates chain"
    },
    "Absolute Pilates": {
        "keywords": ["Absolute Pilates singapore"],
        "color": "#B83B5E",
        "description": "Reformer pilates studio"
    },
    "Breathe Pilates": {
        "keywords": ["Breathe Pilates singapore"],
        "color": "#F9ED69",
        "description": "Reformer pilates specialist"
    },
    "Yoga Movement": {
        "keywords": ["Yoga Movement singapore"],
        "color": "#252A34",
        "description": "Community yoga studio"
    },
    "Flow Athletic": {
        "keywords": ["Flow Athletic singapore"],
        "color": "#FFFFD2",
        "description": "Boutique fitness studio"
    },
    "Off Duty Pilates": {
        "keywords": ["Off Duty Pilates singapore"],
        "color": "#FFB6C1",
        "description": "Boutique pilates studio"
    },
    "Wunderbody Pilates": {
        "keywords": ["Wunderbody singapore"],
        "color": "#FFD700",
        "description": "Reformer pilates studio"
    }
}

# Output file paths
PILATES_OUTPUT_FILE = "results/pilates_locations.csv"
YOGA_OUTPUT_FILE = "results/yoga_locations.csv"
COMBINED_OUTPUT_FILE = "results/pilates_yoga_all_locations.csv"
HTML_OUTPUT_FILE = "results/pilates_yoga_interactive_map.html"

