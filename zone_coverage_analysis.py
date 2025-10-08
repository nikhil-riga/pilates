#!/usr/bin/env python3
"""
Enhanced Zone Coverage Analysis for Singapore
Verifies that all major regions of Singapore are covered in the scraper
"""

from pilates_yoga_config import SINGAPORE_SEARCH_LOCATIONS, SINGAPORE_BOUNDS


def analyze_coverage():
    """Analyze coverage of Singapore zones"""
    print("🗺️  ENHANCED SINGAPORE ZONE COVERAGE ANALYSIS")
    print("=" * 80)
    print(f"Total search locations: {len(SINGAPORE_SEARCH_LOCATIONS)}\n")
    
    # Define all major planning areas/regions in Singapore
    coverage_checklist = {
        'Central Region': {
            'areas': [
                'Orchard', 'Marina Bay', 'Chinatown', 'Little India', 'Kampong Glam',
                'Raffles Place', 'City Hall', 'Clarke Quay', 'Rochor', 'Farrer Park', 'Novena',
                'Bishan', 'Toa Payoh', 'Serangoon', 'Queenstown', 'Redhill', 'Tiong Bahru',
                'Outram', 'Bukit Merah', 'Kallang', 'Boon Keng', 'Potong Pasir', 'MacPherson',
                'Mountbatten', 'Lavender', 'Bugis', 'Dhoby Ghaut', 'Somerset'
            ],
            'description': 'CBD, shopping, residential hubs'
        },
        'East Region': {
            'areas': [
                'Tampines', 'Tampines North', 'Bedok', 'Pasir Ris', 'Changi', 'Changi Village',
                'Changi Business Park', 'Tanah Merah', 'Geylang', 'Aljunied', 'Eunos',
                'Kembangan', 'Simei', 'Expo', 'Paya Lebar', 'Dakota', 'Katong',
                'Marine Parade', 'Bedok Reservoir', 'Loyang', 'Pasir Ris Park'
            ],
            'description': 'Residential estates, beaches, airport area'
        },
        'North Region': {
            'areas': [
                'Woodlands', 'Sembawang', 'Yishun', 'Ang Mo Kio',
                'Admiralty', 'Marsiling', 'Kranji'
            ],
            'description': 'Residential estates near Malaysia'
        },
        'North-East Region': {
            'areas': [
                'Hougang', 'Punggol', 'Punggol North', 'Sengkang', 'Seletar'
            ],
            'description': 'Newer residential estates'
        },
        'West Region': {
            'areas': [
                'Jurong East', 'Jurong West', 'Bukit Batok', 'Bukit Panjang',
                'Choa Chu Kang', 'Clementi', 'Tuas', 'Pioneer', 'Gul Circle',
                'Boon Lay', 'Lakeside', 'Chinese Garden', 'Dover', 'Buona Vista'
            ],
            'description': 'Industrial, business parks, residential'
        },
        'Islands': {
            'areas': ['Sentosa'],
            'description': 'Resort & entertainment'
        }
    }
    
    # Check coverage for each region
    total_areas = 0
    total_covered = 0
    
    for region, data in coverage_checklist.items():
        print(f"\n📍 {region.upper()}")
        print(f"   {data['description']}")
        print(f"   {'-' * 70}")
        
        areas = data['areas']
        covered = 0
        missing = []
        
        for area in areas:
            total_areas += 1
            is_covered = any(area.lower() in loc.lower() for loc in SINGAPORE_SEARCH_LOCATIONS)
            
            if is_covered:
                covered += 1
                total_covered += 1
                print(f"   ✅ {area}")
            else:
                missing.append(area)
                print(f"   ❌ {area} - MISSING!")
        
        coverage_pct = (covered / len(areas)) * 100
        print(f"\n   Coverage: {covered}/{len(areas)} ({coverage_pct:.1f}%)")
        
        if missing:
            print(f"   ⚠️  Missing areas: {', '.join(missing)}")
    
    # Overall summary
    print(f"\n{'=' * 80}")
    print("📊 OVERALL COVERAGE SUMMARY")
    print(f"{'=' * 80}")
    
    overall_pct = (total_covered / total_areas) * 100
    print(f"Total areas covered: {total_covered}/{total_areas} ({overall_pct:.1f}%)")
    print(f"Total search locations: {len(SINGAPORE_SEARCH_LOCATIONS)}")
    
    if overall_pct >= 95:
        print("🎉 EXCELLENT! Near-complete coverage of Singapore")
    elif overall_pct >= 85:
        print("✅ VERY GOOD! Strong coverage of Singapore")
    elif overall_pct >= 75:
        print("👍 GOOD! Most major areas covered")
    elif overall_pct >= 60:
        print("⚠️  MODERATE - Some areas missing")
    else:
        print("❌ POOR - Many areas not covered")
    
    return overall_pct


def compare_with_previous():
    """Compare with areas that were previously missing"""
    print(f"\n{'=' * 80}")
    print("🔍 IMPROVEMENTS OVER PREVIOUS SCRAPERS")
    print(f"{'=' * 80}")
    
    previously_missing = {
        'Central': ['Raffles Place', 'City Hall', 'Clarke Quay', 'Rochor', 'Farrer Park', 'Novena',
                    'Lavender', 'Bugis', 'Dhoby Ghaut', 'Somerset'],
        'East': ['Tampines North', 'Changi Business Park', 'Tanah Merah'],
        'North': ['Admiralty', 'Marsiling', 'Kranji'],
        'North-East': ['Seletar', 'Punggol North'],
        'West': ['Tuas', 'Pioneer', 'Gul Circle', 'Boon Lay', 'Lakeside', 
                 'Chinese Garden', 'Dover', 'Buona Vista']
    }
    
    print("\nAreas that were MISSING in previous scrapers but NOW INCLUDED:\n")
    
    total_improvements = 0
    for region, areas in previously_missing.items():
        print(f"📍 {region}:")
        for area in areas:
            is_covered = any(area.lower() in loc.lower() for loc in SINGAPORE_SEARCH_LOCATIONS)
            if is_covered:
                print(f"   ✅ {area} - NOW COVERED")
                total_improvements += 1
            else:
                print(f"   ❌ {area} - still missing")
    
    total_previously_missing = sum(len(areas) for areas in previously_missing.values())
    improvement_pct = (total_improvements / total_previously_missing) * 100
    
    print(f"\n📈 Improvement Score: {total_improvements}/{total_previously_missing} ({improvement_pct:.1f}%)")
    print(f"   Previously missing areas now covered!")
    
    return total_improvements


def show_location_density():
    """Show location density by region"""
    print(f"\n{'=' * 80}")
    print("📊 SEARCH LOCATION DENSITY BY REGION")
    print(f"{'=' * 80}")
    
    regions = {
        'Central': 0,
        'East': 0,
        'North': 0,
        'North-East': 0,
        'West': 0,
        'Islands': 0
    }
    
    region_keywords = {
        'Central': ['orchard', 'marina bay', 'chinatown', 'little india', 'raffles', 'city hall',
                    'clarke quay', 'rochor', 'farrer', 'novena', 'bishan', 'toa payoh', 'serangoon',
                    'queenstown', 'redhill', 'tiong bahru', 'outram', 'bukit merah', 'kallang',
                    'boon keng', 'potong pasir', 'macpherson', 'mountbatten', 'lavender', 'bugis',
                    'dhoby ghaut', 'somerset'],
        'East': ['tampines', 'bedok', 'pasir ris', 'changi', 'geylang', 'aljunied', 'eunos',
                 'kembangan', 'simei', 'expo', 'paya lebar', 'dakota', 'katong', 'marine parade',
                 'loyang', 'tanah merah'],
        'North': ['woodlands', 'sembawang', 'yishun', 'ang mo kio', 'admiralty', 'marsiling', 'kranji'],
        'North-East': ['hougang', 'punggol', 'sengkang', 'seletar'],
        'West': ['jurong', 'bukit batok', 'bukit panjang', 'choa chu kang', 'clementi', 'tuas',
                 'pioneer', 'gul circle', 'boon lay', 'lakeside', 'chinese garden', 'dover', 'buona vista'],
        'Islands': ['sentosa']
    }
    
    for location in SINGAPORE_SEARCH_LOCATIONS:
        if location == "Singapore":
            continue
        
        location_lower = location.lower()
        for region, keywords in region_keywords.items():
            if any(kw in location_lower for kw in keywords):
                regions[region] += 1
                break
    
    print("\nNumber of search locations per region:")
    total = sum(regions.values())
    
    for region, count in sorted(regions.items(), key=lambda x: x[1], reverse=True):
        pct = (count / total * 100) if total > 0 else 0
        bar = '█' * int(pct / 2)
        print(f"  {region:15} {count:3} locations  {bar} {pct:.1f}%")
    
    print(f"\nTotal: {total} locations (excluding 'Singapore' general search)")


def main():
    """Main analysis function"""
    print("\n" + "🌏 " * 40)
    
    # Run coverage analysis
    coverage = analyze_coverage()
    
    # Compare improvements
    improvements = compare_with_previous()
    
    # Show density
    show_location_density()
    
    # Final verdict
    print(f"\n{'=' * 80}")
    print("✨ FINAL VERDICT")
    print(f"{'=' * 80}")
    
    if coverage >= 95 and improvements >= 20:
        print("🎉 EXCELLENT! This scraper has comprehensive coverage of Singapore!")
        print("   All major regions are well-represented with significantly improved coverage.")
    elif coverage >= 85:
        print("✅ VERY GOOD! Strong coverage across Singapore with notable improvements.")
    elif coverage >= 75:
        print("👍 GOOD! Decent coverage but room for minor improvements.")
    else:
        print("⚠️  Coverage could be improved further.")
    
    print(f"\n📌 Key Stats:")
    print(f"   • Overall coverage: {coverage:.1f}%")
    print(f"   • New areas added: {improvements}")
    print(f"   • Total search locations: {len(SINGAPORE_SEARCH_LOCATIONS)}")
    print(f"   • Geographic bounds: {SINGAPORE_BOUNDS}")
    print("\n" + "🌏 " * 40 + "\n")


if __name__ == "__main__":
    main()


