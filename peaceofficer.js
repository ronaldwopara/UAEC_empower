document.addEventListener("DOMContentLoaded", function() {

    // Initialize the map with a default center (will update to user location)
    var map = L.map('map').setView([53.5461, -113.4938], 13); // default Edmonton

    // Add OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    // Try to get the user's current location
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(function(position) {
            var userLat = position.coords.latitude;
            var userLng = position.coords.longitude;

            // Center the map on user
            map.setView([userLat, userLng], 14);

            // Add marker for user
            L.marker([userLat, userLng]).addTo(map)
                .bindPopup("You are here")
                .openPopup();
        }, function(error) {
            console.error("Geolocation error:", error);
        });
    } else {
        console.log("Geolocation is not supported by this browser.");
    }

    // Peace officer locations
    var officers = [
        { name: "Officer A", lat: 53.5500, lng: -113.5000 },
        { name: "Officer B", lat: 53.5400, lng: -113.4800 },
        { name: "Officer C", lat: 53.5350, lng: -113.4950 }
    ];

    // Add markers for each officer
    officers.forEach(function(officer) {
        L.marker([officer.lat, officer.lng])
            .addTo(map)
            .bindPopup(officer.name);
    });

});
