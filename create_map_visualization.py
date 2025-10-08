#!/usr/bin/env python3
"""
Create interactive map visualization for Pilates & Yoga studios
"""

import pandas as pd
import folium
from folium.plugins import MarkerCluster, Search
import os

# Read the edited data
df = pd.read_csv('results/pilates_yoga_all_locations_edited.csv')

print(f"📊 Creating map for {len(df)} studios...")

# Define a beautiful color scheme for each category
COLOR_SCHEME = {
    'Yoga': '#FF6B6B',                      # Coral Red
    'Group Reformer Pilates': '#4ECDC4',    # Turquoise
    'Physio / Individual Pilates': '#FF8C42',  # Bright Orange
    'Tirisula': '#FFD93D',                  # Yellow Gold (swapped)
    'Dance/Movement/Others': '#9B59B6'      # Purple (swapped)
}

ICON_SCHEME = {
    'Yoga': 'om',
    'Group Reformer Pilates': 'users',
    'Physio / Individual Pilates': 'user',
    'Tirisula': 'star',
    'Dance/Movement/Others': 'music'
}

# Center map on Singapore
singapore_center = [1.3521, 103.8198]
m = folium.Map(
    location=singapore_center,
    zoom_start=12,
    tiles='CartoDB positron'
)

# Create feature groups for each category (for layer control)
feature_groups = {}
for category in COLOR_SCHEME.keys():
    feature_groups[category] = folium.FeatureGroup(name=category)

# Store all markers for search functionality
all_markers = []

# Add markers for each studio
print("Adding markers to map...")
for idx, row in df.iterrows():
    if pd.notna(row['latitude']) and pd.notna(row['longitude']):
        category = row['brand_new']
        
        # Get color and icon
        color = COLOR_SCHEME.get(category, '#808080')
        icon_name = ICON_SCHEME.get(category, 'info-sign')
        
        # Create popup content
        popup_html = f"""
        <div style="font-family: Arial, sans-serif; width: 250px;">
            <h4 style="margin: 0 0 10px 0; color: {color};">{row['name']}</h4>
            <p style="margin: 5px 0;"><b>Category:</b> {category}</p>
            <p style="margin: 5px 0;"><b>Address:</b> {row['formatted_address']}</p>
            <p style="margin: 5px 0;"><b>Rating:</b> {'⭐' * int(row['rating']) if pd.notna(row['rating']) else 'N/A'} 
               {f"({row['rating']:.1f})" if pd.notna(row['rating']) else ''}</p>
            <p style="margin: 5px 0;"><b>Reviews:</b> {int(row['user_ratings_total']) if pd.notna(row['user_ratings_total']) else 'N/A'}</p>
        </div>
        """
        
        # Create marker with CircleMarker for highlighting effect
        # Add custom class with studio name as data attribute
        marker = folium.CircleMarker(
            location=[row['latitude'], row['longitude']],
            radius=8,
            popup=folium.Popup(popup_html, max_width=300),
            tooltip=folium.Tooltip(row['name']),
            fill=True,
            fillColor=color,
            fillOpacity=0.8,
            color='white',
            weight=2,
        )
        
        # Just use the marker as is - tooltip contains the name
        marker._name = 'circle_marker'
        
        marker.add_to(feature_groups[category])
        all_markers.append({
            'name': row['name'],
            'lat': row['latitude'],
            'lng': row['longitude'],
            'category': category,
            'color': color
        })

# Add all feature groups to map
for fg in feature_groups.values():
    fg.add_to(m)

# Add layer control
folium.LayerControl(position='topright', collapsed=False).add_to(m)

# Add legend
legend_html = '''
<div style="position: fixed; 
            bottom: 50px; left: 50px; width: 220px; height: auto; 
            background-color: white; z-index:9999; font-size:14px;
            border:2px solid grey; border-radius: 5px; padding: 10px">
<h4 style="margin-top: 0; margin-bottom: 10px;">Studio Categories</h4>
'''

for category, color in COLOR_SCHEME.items():
    count = len(df[df['brand_new'] == category])
    legend_html += f'''
    <div style="margin: 5px 0;">
        <i class="fa fa-circle" style="color:{color}; margin-right: 8px;"></i>
        <span style="font-weight: bold;">{category}</span>
        <span style="color: #666; font-size: 12px;">({count})</span>
    </div>
    '''

legend_html += f'''
<hr style="margin: 10px 0;">
<div style="font-size: 12px; color: #666;">
    <b>Total Studios:</b> {len(df)}
</div>
</div>
'''

m.get_root().html.add_child(folium.Element(legend_html))

# Add title and search box
title_search_html = '''
<div style="position: fixed; 
            top: 10px; left: 50%; transform: translateX(-50%);
            background-color: white; z-index:9999;
            border:2px solid grey; border-radius: 5px; padding: 10px 20px;">
    <h3 style="margin: 0; color: #333;">Singapore Pilates & Yoga Studios Map</h3>
    <p style="margin: 5px 0 10px 0; font-size: 12px; color: #666;">584 Studios • 100% Coverage</p>
    <div style="display: flex; gap: 5px;">
        <input type="text" id="studioSearch" placeholder="Search for a studio..." 
               style="padding: 8px; border: 1px solid #ccc; border-radius: 4px; width: 300px; font-size: 14px;">
        <button onclick="clearSearch()" 
                style="padding: 8px 15px; background-color: #ff6b6b; color: white; border: none; 
                       border-radius: 4px; cursor: pointer; font-size: 14px;">Clear</button>
    </div>
    <div id="searchResults" style="margin-top: 5px; font-size: 12px; color: #666;"></div>
</div>

<script>
// Store original marker styles
let originalStyles = new Map();
let searchTimeout;
let markerCache = null;

// Wait for map to load
setTimeout(initializeSearch, 1000);

function initializeSearch() {
    document.getElementById('studioSearch').addEventListener('input', function(e) {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(() => searchStudios(e.target.value), 300);
    });
}

function getMarkersWithTooltips() {
    if (markerCache) return markerCache;
    
    const markers = [];
    const paths = document.querySelectorAll('path.leaflet-interactive');
    
    paths.forEach(path => {
        // Try to find the tooltip/title element
        let titleEl = path.querySelector('title');
        if (!titleEl) {
            // Look in siblings
            const parent = path.parentElement;
            if (parent) {
                titleEl = parent.querySelector('title');
            }
        }
        
        if (titleEl) {
            markers.push({
                element: path,
                name: titleEl.textContent.trim()
            });
        }
    });
    
    markerCache = markers;
    console.log('Found', markers.length, 'markers with names');
    return markers;
}

function searchStudios(searchTerm) {
    const resultsDiv = document.getElementById('searchResults');
    
    if (!searchTerm || searchTerm.length < 2) {
        clearSearch();
        return;
    }
    
    const markers = getMarkersWithTooltips();
    let matchCount = 0;
    let foundMarkers = [];
    const searchLower = searchTerm.toLowerCase();
    
    markers.forEach(({element, name}) => {
        const matches = name.toLowerCase().includes(searchLower);
        
        if (matches) {
            matchCount++;
            foundMarkers.push(name);
            
            // Store original style if not already stored
            if (!originalStyles.has(element)) {
                originalStyles.set(element, {
                    stroke: element.getAttribute('stroke') || element.style.stroke,
                    strokeWidth: element.getAttribute('stroke-width') || element.style.strokeWidth,
                    strokeOpacity: element.getAttribute('stroke-opacity') || element.style.strokeOpacity,
                    fillOpacity: element.getAttribute('fill-opacity') || element.style.fillOpacity
                });
            }
            
            // Highlight matched marker with red border and glow
            element.setAttribute('stroke', '#FF0000');
            element.setAttribute('stroke-width', '5');
            element.setAttribute('stroke-opacity', '1');
            element.style.filter = 'drop-shadow(0 0 10px rgba(255, 0, 0, 0.9))';
            element.style.zIndex = '1000';
            
            // Bring to front
            if (element.parentNode) {
                element.parentNode.appendChild(element);
            }
        } else {
            // Restore original style for non-matches
            if (originalStyles.has(element)) {
                const orig = originalStyles.get(element);
                element.setAttribute('stroke', orig.stroke);
                element.setAttribute('stroke-width', orig.strokeWidth);
                element.setAttribute('stroke-opacity', orig.strokeOpacity);
            }
            // Dim non-matching markers
            element.setAttribute('fill-opacity', '0.2');
            element.setAttribute('stroke-opacity', '0.2');
            element.style.filter = 'none';
        }
    });
    
    if (matchCount > 0) {
        resultsDiv.innerHTML = `<span style="color: #28a745; font-weight: bold;">✓ Found ${matchCount} studio(s)</span>`;
        if (matchCount <= 5) {
            resultsDiv.innerHTML += '<br><span style="font-size: 11px;">' + 
                foundMarkers.slice(0, 5).map(n => `• ${n}`).join('<br>') + '</span>';
        }
    } else {
        resultsDiv.innerHTML = '<span style="color: #dc3545; font-weight: bold;">✗ No studios found</span>';
    }
}

function clearSearch() {
    document.getElementById('studioSearch').value = '';
    document.getElementById('searchResults').innerHTML = '';
    
    const markers = getMarkersWithTooltips();
    
    markers.forEach(({element}) => {
        // Restore original styles
        if (originalStyles.has(element)) {
            const orig = originalStyles.get(element);
            element.setAttribute('stroke', orig.stroke);
            element.setAttribute('stroke-width', orig.strokeWidth);
            element.setAttribute('stroke-opacity', orig.strokeOpacity);
            element.setAttribute('fill-opacity', orig.fillOpacity);
        } else {
            // Reset to defaults
            element.setAttribute('fill-opacity', '0.8');
            element.setAttribute('stroke-opacity', '1');
        }
        element.style.filter = 'none';
        element.style.zIndex = '';
    });
    
    originalStyles.clear();
}
</script>
'''
m.get_root().html.add_child(folium.Element(title_search_html))

# Save map
output_file = 'results/pilates_yoga_interactive_map.html'
m.save(output_file)

print(f"✅ Map saved to: {output_file}")
print(f"\n📊 Summary:")
for category, color in COLOR_SCHEME.items():
    count = len(df[df['brand_new'] == category])
    print(f"   {category:25} {count:3} studios")
print(f"\n🎨 Color Scheme:")
for category, color in COLOR_SCHEME.items():
    print(f"   {category:25} {color}")

