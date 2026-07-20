import geopandas as gpd
from rapidfuzz import process, fuzz

# Load your bus stop GeoJSON
stops = gpd.read_file("sbybusALL.geojson")

# Check your columns to find the stop name field
print(stops.columns)

# Replace "name" if your column has another name
name_column = "name"


# R4 stop list
r4_stops = [
    "Terminal Purabaya",
    "Dukuh Menanggal",
    "Siwalankerto",
    "Taman Pelangi",
    # "Jemursari 1A", or 2A
    "RSI Jemursari A",
    "Kantor Pertamina A",
    "Kantor Dinas Kesehatan A",
    # "Prapen Indah Timur A",
    "Sidosermo Indah",
    "Nginden A",
    "Terminal Bratang",
    "Taman Flora A",
    "UBAYA Ngagel B",
    "Krukah Timur",
    "Ngagel Jaya A",
    "Puskesmas Pucang Sewu A",
    "Gedung Pamulangan A",
    # "Gubeng Kertajaya A",
    "Gubeng Airlangga",
    "Lapangan Hoki",
    "UNAIR Kampus A",
    "Kedung Tarukan A",
    "MojoKidul A",
    "SMKN 5 A",
    # "Dharmahusada Utara A"
    "Simpang Dharmahusada Utara 1",
    "Kalikepiting",
    "Kalijudan Indah A",
    "SMP Hidayatul Ummah",
    "Mulyorejo B",
    # "UNAIR 2",
    # "RS Unair",
    # "Unair Kampus C",
    "Suterejo Barat",
    "Dharmahusada Regency"
    "Galaxy 2",
    "Kertajaya Indah 2",
    "Bundaran ITS",
    "PENS B",
    "PENS A",
    "ITS",
    "KONI MERR",
    "Galaxy 1",
    "Unair 1",
    "Airlangga Convention Center",
    "SMA Hidayatul Ummah",
    "Kalijudan Indah 2",
    "Simpang Dharmahusada Utara 2",
    "Dharmahusada Utara B",
    "SWK Dharmahusada",
    "SMKN 5 B",
    "Mojokidul B",
    "Kedung Tarukan B",
    "UNAIR Kampus A",
    "RSUD Soetomo",
    "UNAIR Kampus B",
    # "Gubeng Kertajaya B",
    "Gedung Pamulangan B",
    "Puskesmas Pucang Sewu B",
    "Ngagel Jaya B",
    "Bilka",
    "UBAYA Ngagel A",
    "Taman Flora B",
    "Manyar",
    "Nginden B",
    "SMAN 16",
    # "Prapen Indah Timur B",
    "Kantor Dinas Kesehatan B",
    "Kantor Pertamina B",
    "RSI Jemursari B",
    "Jemursari 1B",
    "Jemursari 1B",
    "Jemur Ngawinan",
    "Siwalankerto 2",
    "Kertomenanggal",
    "Terminal Purabaya"
]


# Find fuzzy matches
matches = []

osm_names = stops[name_column].dropna().tolist()

for stop in r4_stops:
    result = process.extractOne(
        stop,
        osm_names,
        scorer=fuzz.token_sort_ratio
    )

    if result:
        osm_name, score, index = result

        matches.append({
            "r4_name": stop,
            "osm_name": osm_name,
            "score": score
        })


matches = gpd.GeoDataFrame(matches)

print(matches)

# Save matches to text file
matches.to_csv("matches.txt", sep="\t", index=False)