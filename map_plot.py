import folium

def plot_map(lat, lon):
    m = folium.Map(location=[lat, lon], zoom_start=15)
    folium.Marker(
        location=[lat, lon],
        popup="Detected Waste Here",
        icon=folium.Icon(color="red", icon="trash")
    ).add_to(m)
    return m
