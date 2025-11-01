document.getElementById("reportForm").addEventListener("submit", (e) => {
    e.preventDefault(); // stop page from refreshing
  
    const description = document.getElementById("description").value;
    const photo = document.getElementById("photo").files[0];
  
    // You can show a simple confirmation for now
    document.getElementById("status").innerText = "Your report has been submitted!";
  
    console.log("Description:", description);
    console.log("Photo:", photo);
  });

const StationsLine = {
    Capital: ["Clareview", "Belvedere", "Coliseum", "Stadium", "Churchill", "Central",
        "Bay/Enterprise Square", "Corona", "Government Centre", "University",
        "Health Sciences/Jubilee", "McKernan/Belgravia", "South Campus/Fort Edmonton Park",
        "Southgate", "Century Park"],
    Metro: ["NAIT", "Kingsway", "MacEwan", "Churchill", "Central", "Bay/Enterprise Square",
        "Corona", "Government Centre", "University", "Health Sciences/Jubilee"],
    Valley: ["Mill Woods", "Davies", "Muttart", "Downtown", "West Edmonton Mall"]
  };

var trainLine = document.getElementById("trainline");
var stationSelect = document.getElementById("station");

// Add event listener to train line dropdown
trainLine.addEventListener("change", function() {
    var selectedTrainLine = trainLine.value;

    // Clear previous station options
    stationSelect.innerHTML = '<option value="">Select Station</option>';

    // Stop if no line selected
    if (selectedTrainLine == "") {
        return;
    }

    // Get stations for the selected line
    var stations = StationsLine[selectedTrainLine];

    // Add stations to dropdown
    stations.forEach(function(station) {
        var option = document.createElement("option");
        option.value = station;
        option.textContent = station;
        stationSelect.appendChild(option);

    });
});