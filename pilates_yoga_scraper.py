#!/usr/bin/env python3
"""
Comprehensive Pilates & Yoga Studio Scraper for Singapore
Searches for all pilates and yoga studios using Google Places API with enhanced coverage
"""

import sys
import os
import time
import pandas as pd
from typing import Dict, Any, List

# Add parent directory to path to import the base scraper
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from google_maps_scraper import GoogleMapsExtractor
from pilates_yoga_config import (
    GOOGLE_MAPS_API_KEY,
    SINGAPORE_BOUNDS,
    SINGAPORE_SEARCH_LOCATIONS,
    PILATES_KEYWORDS,
    YOGA_KEYWORDS,
    COMBINED_KEYWORDS,
    BRAND_SEARCHES,
    PILATES_OUTPUT_FILE,
    YOGA_OUTPUT_FILE,
    COMBINED_OUTPUT_FILE,
    HTML_OUTPUT_FILE
)


def search_studios(extractor: GoogleMapsExtractor, keywords: List[str], category: str) -> pd.DataFrame:
    """
    Search for studios using a list of keywords
    
    Args:
        extractor: GoogleMapsExtractor instance
        keywords: List of search keywords
        category: Category name for logging (e.g., "Pilates", "Yoga")
    
    Returns:
        DataFrame with found locations
    """
    print(f"\n{'='*50}")
    print(f"SEARCHING FOR {category.upper()} STUDIOS")
    print(f"{'='*50}")
    
    all_locations: List[Dict[str, Any]] = []
    seen_place_ids = set()
    seen_names_addresses = set()
    
    total_searches = len(keywords) * len(SINGAPORE_SEARCH_LOCATIONS)
    search_count = 0
    
    print(f"\nSearching {len(keywords)} keywords × {len(SINGAPORE_SEARCH_LOCATIONS)} locations")
    print(f"Total searches: {total_searches}")
    
    for keyword in keywords:
        print(f"\n🔍 Keyword: {keyword}")
        
        for location in SINGAPORE_SEARCH_LOCATIONS:
            search_count += 1
            print(f"  [{search_count}/{total_searches}] {location}")
            
            places = extractor.search_places(keyword, location)
            
            for place in places:
                place_id = place.get('place_id')
                if place_id in seen_place_ids:
                    continue
                
                name = place.get('name', '').strip().lower()
                address = place.get('formatted_address', '').strip().lower()
                name_address_key = f"{name}|{address}"
                
                if name_address_key in seen_names_addresses:
                    continue
                
                seen_place_ids.add(place_id)
                seen_names_addresses.add(name_address_key)
                
                # Extract data directly from text search (no Place Details call)
                geometry = place.get('geometry', {})
                location_coords = geometry.get('location', {})
                
                loc = {
                    'name': place.get('name', ''),
                    'place_id': place_id,
                    'formatted_address': place.get('formatted_address', ''),
                    'latitude': location_coords.get('lat', 0),
                    'longitude': location_coords.get('lng', 0),
                    'rating': place.get('rating', 0),
                    'user_ratings_total': place.get('user_ratings_total', 0),
                    'search_query': keyword,
                    'search_location': location,
                    'category': category,
                    'brand': 'Independent',
                    'brand_color': '#808080',
                    'brand_description': f'{category} studio'
                }
                all_locations.append(loc)
                print(f"    ✓ Found: {place.get('name', 'Unknown')}")
            
            time.sleep(0.3)
        
        time.sleep(0.5)
    
    df = pd.DataFrame(all_locations)
    if df.empty:
        print(f"No {category} studios found")
        return df
    
    # Deduplicate
    print(f"\n📊 Deduplicating: {len(df)} initial results")
    df = df.drop_duplicates(subset=['place_id'])
    print(f"  After place_id: {len(df)}")
    
    df['name_address_lower'] = df['name'].str.lower() + '|' + df['formatted_address'].str.lower()
    df = df.drop_duplicates(subset=['name_address_lower']).drop(columns=['name_address_lower'])
    print(f"  After name+address: {len(df)}")
    
    df['coord_key'] = df['latitude'].round(4).astype(str) + '|' + df['longitude'].round(4).astype(str)
    df = df.drop_duplicates(subset=['coord_key']).drop(columns=['coord_key'])
    print(f"  After coords: {len(df)}")
    
    # Filter to Singapore bounds
    df = df[
        (df['latitude'] >= SINGAPORE_BOUNDS['south']) &
        (df['latitude'] <= SINGAPORE_BOUNDS['north']) &
        (df['longitude'] >= SINGAPORE_BOUNDS['west']) &
        (df['longitude'] <= SINGAPORE_BOUNDS['east'])
    ]
    print(f"  Final {category} studios: {len(df)}")
    
    return df


def search_brands(extractor: GoogleMapsExtractor) -> pd.DataFrame:
    """Search for specific branded studios"""
    print(f"\n{'='*50}")
    print("SEARCHING FOR BRANDED STUDIOS")
    print(f"{'='*50}")
    
    all_locations: List[Dict[str, Any]] = []
    seen_place_ids = set()
    seen_names_addresses = set()
    
    for brand, info in BRAND_SEARCHES.items():
        print(f"\n🏢 Brand: {brand}")
        
        for keyword in info['keywords']:
            print(f"  🔍 {keyword}")
            
            for location in SINGAPORE_SEARCH_LOCATIONS:
                places = extractor.search_places(keyword, location)
                
                for place in places:
                    place_id = place.get('place_id')
                    if place_id in seen_place_ids:
                        continue
                    
                    name = place.get('name', '').strip().lower()
                    address = place.get('formatted_address', '').strip().lower()
                    name_address_key = f"{name}|{address}"
                    
                    if name_address_key in seen_names_addresses:
                        continue
                    
                    seen_place_ids.add(place_id)
                    seen_names_addresses.add(name_address_key)
                    
                    # Extract data directly from text search (no Place Details call)
                    geometry = place.get('geometry', {})
                    location_coords = geometry.get('location', {})
                    
                    loc = {
                        'name': place.get('name', ''),
                        'place_id': place_id,
                        'formatted_address': place.get('formatted_address', ''),
                        'latitude': location_coords.get('lat', 0),
                        'longitude': location_coords.get('lng', 0),
                        'rating': place.get('rating', 0),
                        'user_ratings_total': place.get('user_ratings_total', 0),
                        'search_query': keyword,
                        'search_location': location,
                        'category': 'Branded',
                        'brand': brand,
                        'brand_color': info['color'],
                        'brand_description': info['description']
                    }
                    all_locations.append(loc)
                    print(f"    ✓ Found: {place.get('name', 'Unknown')}")
                
                time.sleep(0.3)
            
            time.sleep(0.5)
    
    df = pd.DataFrame(all_locations)
    if df.empty:
        print("No branded studios found")
        return df
    
    # Deduplicate
    print(f"\n📊 Deduplicating brands: {len(df)} initial results")
    df = df.drop_duplicates(subset=['place_id'])
    print(f"  After place_id: {len(df)}")
    
    df['name_address_lower'] = df['name'].str.lower() + '|' + df['formatted_address'].str.lower()
    df = df.drop_duplicates(subset=['name_address_lower']).drop(columns=['name_address_lower'])
    print(f"  After name+address: {len(df)}")
    
    df['coord_key'] = df['latitude'].round(4).astype(str) + '|' + df['longitude'].round(4).astype(str)
    df = df.drop_duplicates(subset=['coord_key']).drop(columns=['coord_key'])
    print(f"  After coords: {len(df)}")
    
    # Filter to Singapore bounds
    df = df[
        (df['latitude'] >= SINGAPORE_BOUNDS['south']) &
        (df['latitude'] <= SINGAPORE_BOUNDS['north']) &
        (df['longitude'] >= SINGAPORE_BOUNDS['west']) &
        (df['longitude'] <= SINGAPORE_BOUNDS['east'])
    ]
    print(f"  Final branded studios: {len(df)}")
    
    return df


def create_coverage_report(df: pd.DataFrame):
    """Create a coverage report showing distribution across Singapore"""
    print(f"\n{'='*50}")
    print("COVERAGE REPORT")
    print(f"{'='*50}")
    
    # Analyze by search location
    location_counts = {}
    for location in SINGAPORE_SEARCH_LOCATIONS:
        if location == "Singapore":
            continue
        count = len(df[df['search_location'] == location])
        if count > 0:
            location_counts[location] = count
    
    # Group by region
    regions = {
        'Central': ['Orchard', 'Marina Bay', 'Chinatown', 'Little India', 'Raffles Place', 
                    'City Hall', 'Clarke Quay', 'Rochor', 'Farrer Park', 'Novena',
                    'Bishan', 'Toa Payoh', 'Queenstown', 'Bugis', 'Somerset'],
        'East': ['Tampines', 'Bedok', 'Pasir Ris', 'Changi', 'Geylang', 'Katong', 'Marine Parade'],
        'North': ['Woodlands', 'Sembawang', 'Yishun', 'Ang Mo Kio', 'Admiralty', 'Marsiling'],
        'North-East': ['Hougang', 'Punggol', 'Sengkang', 'Seletar'],
        'West': ['Jurong', 'Bukit Batok', 'Clementi', 'Buona Vista', 'Boon Lay', 'Lakeside']
    }
    
    print("\n📍 Distribution by Region:")
    for region, keywords in regions.items():
        count = sum(1 for loc in df['search_location'] if any(kw in loc for kw in keywords))
        print(f"  {region:15} {count:4} studios")
    
    print(f"\n📊 Top 10 Locations:")
    sorted_locations = sorted(location_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    for location, count in sorted_locations:
        location_short = location.replace(', Singapore', '')
        print(f"  {location_short:30} {count:3} studios")


def main():
    """Main scraper function"""
    if GOOGLE_MAPS_API_KEY == "YOUR_API_KEY_HERE":
        print("❌ Configure GOOGLE_MAPS_API_KEY in pilates_yoga_config.py")
        return
    
    print("🧘 Starting Pilates & Yoga Studio Scraper")
    print(f"🌏 Coverage: {len(SINGAPORE_SEARCH_LOCATIONS)} locations across Singapore")
    print(f"📍 Enhanced coverage including previously missing areas")
    
    extractor = GoogleMapsExtractor(GOOGLE_MAPS_API_KEY)
    
    # Search for Pilates studios
    pilates_df = search_studios(extractor, PILATES_KEYWORDS, "Pilates")
    
    # Search for Yoga studios
    yoga_df = search_studios(extractor, YOGA_KEYWORDS, "Yoga")
    
    # Search for combined (studios offering both)
    combined_df = search_studios(extractor, COMBINED_KEYWORDS, "Pilates & Yoga")
    
    # Search for branded studios
    brands_df = search_brands(extractor)
    
    # Combine all results
    all_dfs = [pilates_df, yoga_df, combined_df, brands_df]
    all_dfs = [df for df in all_dfs if not df.empty]
    
    if not all_dfs:
        print("❌ No studios found!")
        return
    
    combined_all = pd.concat(all_dfs, ignore_index=True)
    
    # Final deduplication
    print(f"\n{'='*50}")
    print("FINAL DEDUPLICATION")
    print(f"{'='*50}")
    print(f"Total results before final dedup: {len(combined_all)}")
    
    combined_all = combined_all.drop_duplicates(subset=['place_id'])
    print(f"After place_id dedup: {len(combined_all)}")
    
    combined_all['name_address_lower'] = combined_all['name'].str.lower() + '|' + combined_all['formatted_address'].str.lower()
    combined_all = combined_all.drop_duplicates(subset=['name_address_lower']).drop(columns=['name_address_lower'])
    print(f"After name+address dedup: {len(combined_all)}")
    
    # Save results
    os.makedirs(os.path.dirname(COMBINED_OUTPUT_FILE), exist_ok=True)
    
    if not pilates_df.empty:
        pilates_df.to_csv(PILATES_OUTPUT_FILE, index=False)
        print(f"\n✅ Saved {len(pilates_df)} Pilates studios to {PILATES_OUTPUT_FILE}")
    
    if not yoga_df.empty:
        yoga_df.to_csv(YOGA_OUTPUT_FILE, index=False)
        print(f"✅ Saved {len(yoga_df)} Yoga studios to {YOGA_OUTPUT_FILE}")
    
    combined_all.to_csv(COMBINED_OUTPUT_FILE, index=False)
    print(f"✅ Saved {len(combined_all)} total studios to {COMBINED_OUTPUT_FILE}")
    
    # Create coverage report
    create_coverage_report(combined_all)
    
    # Summary statistics
    print(f"\n{'='*50}")
    print("SUMMARY")
    print(f"{'='*50}")
    print(f"Total unique studios found: {len(combined_all)}")
    print(f"  • Pilates-focused: {len(pilates_df)}")
    print(f"  • Yoga-focused: {len(yoga_df)}")
    print(f"  • Combined offerings: {len(combined_df)}")
    print(f"  • Branded studios: {len(brands_df)}")
    
    # Brand breakdown
    if 'brand' in combined_all.columns:
        print(f"\n📊 Brand Distribution:")
        brand_counts = combined_all['brand'].value_counts()
        for brand, count in brand_counts.head(10).items():
            print(f"  {brand:25} {count:3} locations")
    
    print(f"\n🎉 Scraping complete!")


if __name__ == "__main__":
    main()

