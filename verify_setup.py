#!/usr/bin/env python3
"""
Setup Verification Script for Pilates & Yoga Scraper
Verifies API key, dependencies, and performs a test search
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("🔍 SETUP VERIFICATION")
print("=" * 60)

# Check 1: Python version
print("\n1️⃣  Checking Python version...")
python_version = sys.version_info
if python_version.major >= 3 and python_version.minor >= 7:
    print(f"   ✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
else:
    print(f"   ❌ Python {python_version.major}.{python_version.minor} - Need 3.7+")
    sys.exit(1)

# Check 2: Required packages
print("\n2️⃣  Checking required packages...")
required_packages = {
    'requests': 'HTTP requests',
    'pandas': 'Data handling'
}

missing_packages = []
for package, description in required_packages.items():
    try:
        __import__(package)
        print(f"   ✅ {package:15} ({description})")
    except ImportError:
        print(f"   ❌ {package:15} MISSING - {description}")
        missing_packages.append(package)

if missing_packages:
    print(f"\n   Install missing packages:")
    print(f"   pip install {' '.join(missing_packages)}")
    sys.exit(1)

# Check 3: Configuration file
print("\n3️⃣  Checking configuration...")
try:
    from pilates_yoga_config import (
        GOOGLE_MAPS_API_KEY,
        SINGAPORE_BOUNDS,
        SINGAPORE_SEARCH_LOCATIONS,
        PILATES_KEYWORDS,
        YOGA_KEYWORDS,
        COMBINED_KEYWORDS,
        BRAND_SEARCHES
    )
    print(f"   ✅ Configuration loaded")
    print(f"      • Search locations: {len(SINGAPORE_SEARCH_LOCATIONS)}")
    print(f"      • Pilates keywords: {len(PILATES_KEYWORDS)}")
    print(f"      • Yoga keywords: {len(YOGA_KEYWORDS)}")
    print(f"      • Combined keywords: {len(COMBINED_KEYWORDS)}")
    print(f"      • Brands tracked: {len(BRAND_SEARCHES)}")
except ImportError as e:
    print(f"   ❌ Configuration error: {e}")
    sys.exit(1)

# Check 4: API Key
print("\n4️⃣  Checking API key...")
if GOOGLE_MAPS_API_KEY and GOOGLE_MAPS_API_KEY != "YOUR_API_KEY_HERE":
    masked_key = GOOGLE_MAPS_API_KEY[:10] + "..." + GOOGLE_MAPS_API_KEY[-4:]
    print(f"   ✅ API key configured: {masked_key}")
else:
    print(f"   ❌ API key not configured")
    print(f"      Edit pilates_yoga_config.py and set GOOGLE_MAPS_API_KEY")
    sys.exit(1)

# Check 5: Test API connection
print("\n5️⃣  Testing API connection...")
try:
    from google_maps_scraper import GoogleMapsExtractor
    import requests
    
    extractor = GoogleMapsExtractor(GOOGLE_MAPS_API_KEY)
    
    # Simple test search
    print("   Testing with: 'yoga Orchard Singapore'")
    places = extractor.search_places("yoga", "Orchard, Singapore")
    
    if places:
        print(f"   ✅ API working! Found {len(places)} results")
        if len(places) > 0:
            print(f"      Example: {places[0].get('name', 'N/A')}")
    else:
        print(f"   ⚠️  API returned no results (may be normal for test)")
    
except Exception as e:
    print(f"   ❌ API test failed: {e}")
    print(f"      • Check API key is valid")
    print(f"      • Verify Places API is enabled")
    print(f"      • Check billing is set up")
    sys.exit(1)

# Check 6: Output directory
print("\n6️⃣  Checking output directory...")
try:
    output_dir = "results"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"   ✅ Created: {output_dir}/")
    else:
        print(f"   ✅ Exists: {output_dir}/")
except Exception as e:
    print(f"   ❌ Cannot create output directory: {e}")
    sys.exit(1)

# Check 7: Estimate scrape size
print("\n7️⃣  Estimating scrape parameters...")
total_keywords = len(PILATES_KEYWORDS) + len(YOGA_KEYWORDS) + len(COMBINED_KEYWORDS)
brand_keywords = sum(len(info['keywords']) for info in BRAND_SEARCHES.values())
total_searches = (total_keywords + brand_keywords) * len(SINGAPORE_SEARCH_LOCATIONS)

print(f"   📊 Total searches: ~{total_searches:,}")
print(f"   📊 API calls: ~{total_searches:,} (TEXT SEARCH ONLY - no Place Details)")
print(f"   ⏱️  Estimated time: {(total_searches * 0.3 / 60):.0f}-{(total_searches * 0.5 / 60):.0f} minutes")
print(f"   💰 Estimated cost: ${(total_searches * 0.032):.2f} (Text Search only)")
print(f"   💡 Savings vs Place Details: ${(total_searches * 0.017 * 10):.2f} saved!")

# Final summary
print("\n" + "=" * 60)
print("✨ VERIFICATION COMPLETE")
print("=" * 60)
print("\n✅ All checks passed! Ready to scrape.")
print("\nTo start scraping:")
print("   python3 pilates_yoga_scraper.py")
print("\nTo analyze coverage:")
print("   python3 zone_coverage_analysis.py")
print("\n⚠️  Note: The scraper will make many API calls. Monitor your usage!")
print("=" * 60)

