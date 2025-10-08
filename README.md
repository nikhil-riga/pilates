# Pilates & Yoga Studio Scraper for Singapore

A comprehensive Google Places API scraper designed to find **all** Pilates and Yoga studios across Singapore with enhanced geographic coverage.

## 🎯 Features

### Comprehensive Coverage
- **90+ search locations** covering all major regions of Singapore
- **Enhanced coverage** including previously missing areas:
  - Central: Raffles Place, City Hall, Clarke Quay, Rochor, Farrer Park, Novena, Bugis, Somerset
  - East: Tampines North, Changi Business Park, Tanah Merah
  - North: Admiralty, Marsiling, Kranji
  - North-East: Seletar, Punggol North
  - West: Tuas, Pioneer, Gul Circle, Boon Lay, Lakeside, Dover, Buona Vista

### Extensive Keyword Search
- **40+ search keywords** covering:
  - General searches (pilates, yoga, studios)
  - Specific styles:
    - Pilates: Reformer, Mat, Clinical, Classical, Contemporary, Stott, Barre
    - Yoga: Hatha, Vinyasa, Ashtanga, Iyengar, Bikram, Hot, Power, Yin, Restorative, Kundalini, Aerial, Prenatal
  - Combined offerings
  - Context-based searches (near me, best, for beginners)

### Brand Recognition
Searches for **32 popular studio brands** including:
- **Pilates**: Core Collective, Trium Fitness, Pilates Bodyworks, Breathe Pilates, Studio Pilates, Absolute Pilates, Off Duty Pilates, Wunderbody Pilates, STRONG Pilates, Pilates Motiv, The Pilates Works, BodyLove Pilates, Line Pilates, Pilates Fitness, SG Pilates, Absolute You, The Moving Body
- **Yoga**: Pure Yoga, TruYoga, Updog, COMO Shambhala, The Yoga School, Yoga Inc, Humming Puppy, Yoga Movement, Hom Yoga, Tirisula RX Pilates
- **Mixed**: Flow Athletic, Flex Studio, Lab Studios, idō Studio

See `BRAND_LIST.md` for complete details on all tracked brands.

## 📋 Prerequisites

1. **Google Maps API Key** with Places API enabled
2. **Python 3.7+**
3. Required packages:
   ```bash
   pip install requests pandas
   ```

## 🚀 Quick Start

### 1. Configuration
The API key is already configured in `pilates_yoga_config.py`. If you need to change it:

```python
GOOGLE_MAPS_API_KEY = "your-api-key-here"
```

### 2. Run the Scraper
```bash
cd "Pilates & Yoga Scraper"
python pilates_yoga_scraper.py
```

### 3. Check Coverage (Optional)
Verify that all regions of Singapore are covered:
```bash
python zone_coverage_analysis.py
```

## 📊 Output Files

All results are saved in the `results/` directory:

1. **pilates_locations.csv** - All Pilates studios
2. **yoga_locations.csv** - All Yoga studios
3. **pilates_yoga_all_locations.csv** - Combined deduplicated results

### CSV Columns
- `name` - Business name
- `place_id` - Google Places ID (unique)
- `formatted_address` - Full address
- `latitude` / `longitude` - GPS coordinates
- `rating` - Google rating (0-5)
- `user_ratings_total` - Number of reviews
- `search_query` - Keyword that found this location
- `search_location` - Geographic search area
- `category` - Pilates / Yoga / Branded
- `brand` - Brand name (if applicable)
- `brand_color` - Color code for visualization
- `brand_description` - Brand description

**Note**: This scraper uses Text Search only (not Place Details) to minimize API costs. Phone numbers, websites, and business_status are not included.

## 🗺️ Geographic Coverage

### Coverage Breakdown
The scraper divides Singapore into 6 major regions:

| Region | Search Locations | Key Areas |
|--------|-----------------|-----------|
| **Central** | 28+ locations | CBD, Orchard, Marina Bay, Little India, Chinatown, Bugis, Novena, Bishan, Toa Payoh |
| **East** | 21+ locations | Tampines, Bedok, Pasir Ris, Changi, Katong, Marine Parade, Paya Lebar |
| **North** | 7 locations | Woodlands, Yishun, Sembawang, Ang Mo Kio, Admiralty, Marsiling |
| **North-East** | 5 locations | Hougang, Punggol, Sengkang, Seletar |
| **West** | 14+ locations | Jurong East/West, Clementi, Bukit Batok, Choa Chu Kang, Buona Vista, Lakeside |
| **Islands** | 1 location | Sentosa |

### Singapore Bounds
```python
SINGAPORE_BOUNDS = {
    'north': 1.4708,
    'south': 1.2494,
    'east': 104.0245,
    'west': 103.6058
}
```

## 🔍 How It Works

### Search Strategy
1. **Generic Keyword Search** - Broad searches across all locations
2. **Specific Style Search** - Target specific pilates/yoga styles
3. **Brand-Specific Search** - Find known studio chains
4. **Deduplication** - Remove duplicates by:
   - Place ID
   - Name + Address combination
   - GPS coordinates (rounded to 4 decimal places)

### API Rate Limiting
- **0.15s delay** between individual place details requests
- **0.3s delay** between location searches
- **0.5s delay** between keywords
- Ensures compliance with Google Places API rate limits

## 📈 Expected Results

Based on Singapore's fitness market:
- **Pilates Studios**: 50-100 locations expected
- **Yoga Studios**: 100-200 locations expected
- **Combined/Branded**: 30-60 locations expected
- **Total Unique**: 150-300+ locations

## 🔧 Customization

### Add More Keywords
Edit `pilates_yoga_config.py`:
```python
PILATES_KEYWORDS = [
    "pilates singapore",
    "your custom keyword",
    # ... more keywords
]
```

### Add More Locations
```python
SINGAPORE_SEARCH_LOCATIONS = [
    "Singapore",
    "Your Location, Singapore",
    # ... more locations
]
```

### Add More Brands
```python
BRAND_SEARCHES = {
    "Your Brand Name": {
        "keywords": ["Brand singapore", "Brand studio singapore"],
        "color": "#FF0000",
        "description": "Brand description"
    }
}
```

## 📊 Coverage Analysis

Run the zone analysis to verify coverage:
```bash
python zone_coverage_analysis.py
```

This will show:
- ✅ Coverage percentage by region
- 📍 Missing areas (if any)
- 📊 Search location density
- 🔍 Improvements over previous scrapers

## ⚙️ Advanced Usage

### Search Only Pilates
Modify `pilates_yoga_scraper.py` to comment out yoga searches:
```python
# pilates_df = search_studios(extractor, PILATES_KEYWORDS, "Pilates")
# yoga_df = search_studios(extractor, YOGA_KEYWORDS, "Yoga")  # Comment this
```

### Export for Mapping
The CSV files can be imported into:
- **Google My Maps** - For visualization
- **Tableau / Power BI** - For analytics
- **QGIS** - For advanced GIS analysis

### Filter by Rating
```python
# After scraping
df = pd.read_csv('results/pilates_yoga_all_locations.csv')
high_rated = df[df['rating'] >= 4.5]
```

## 🐛 Troubleshooting

### No Results Found
- Check API key is valid and Places API is enabled
- Verify billing is enabled on Google Cloud Console
- Check API quotas haven't been exceeded

### Partial Results
- API may be rate-limited - script includes delays
- Some keywords may return no results in certain areas (expected)

### Duplicate Results
- Deduplication is automatic
- Some businesses may have multiple listings (legitimate)

## 📝 Notes

### API Costs
- **Text Search Only**: $0.032 per request
- **Total searches**: 16 keywords × 77 locations = 1,232 searches
- **Approximate cost**: ~$39 USD (much cheaper than with Place Details!)
- Use sparingly and monitor usage in Google Cloud Console

### Data Freshness
- Data is current as of the scraping date
- Businesses may open/close - re-run periodically
- Google Places data updates continuously

### Coverage Improvements
This scraper includes **20+ additional locations** compared to previous versions:
- Better CBD coverage (Raffles Place, City Hall, Clarke Quay)
- More transport hubs (Bugis, Somerset, Dhoby Ghaut)
- Industrial areas with residential (Buona Vista, Dover)
- Outer regions (Tuas, Pioneer, Kranji)

## 📞 Support

For issues with:
- **Google Places API**: Check [Google Places API Documentation](https://developers.google.com/maps/documentation/places/web-service/overview)
- **Python/Pandas**: Check [Pandas Documentation](https://pandas.pydata.org/docs/)
- **This Scraper**: Review the code comments or modify as needed

## 🎉 Success Criteria

A successful scrape will show:
- ✅ 150-300+ unique locations found
- ✅ Coverage across all 6 regions
- ✅ Mix of independent and branded studios
- ✅ 95%+ areas from checklist covered
- ✅ No API errors or rate limit issues

---

**Happy Scraping! 🧘‍♀️🏋️‍♀️**

