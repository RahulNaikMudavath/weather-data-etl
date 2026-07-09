from etl.extract import extract_weather
from etl.transform import transform_weather_data
from etl.load import load_weather_data

cities = [
    "Bengaluru",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Chennai",
    "Kolkata",
    "Pune",
    "Ahmedabad",
    "Jaipur",
    "Lucknow",
    "Dubai",
    "Singapore",
    "Tokyo",
    "London",
    "Paris",
    "Berlin",
    "Rome",
    "Madrid",
    "Sydney",
    "Melbourne",
    "New York",
    "Los Angeles",
    "Toronto",
    "Moscow",
    "Bangkok",
    "Seoul",
    "Hong Kong",    
    "Cairo",
    "Lagos",
    "Johannesburg",
    "Nairobi",
    "Buenos Aires",
    "Rio de Janeiro",
    "Sao Paulo",
    "Mexico City",
    "Haveri",
    "Belgaum",
    "Hubli",
    "Dharwad",
    "vishakhapatnam",
    "Guntur",
    "Vijayawada",
    "davangere",
    "Mysore",
    "Shimoga",
    "Udupi",
    "Mangalore",
    "Karwar",
    "Goa",
    "Belagavi",
    "Bagalkot",
    "Raichur",
    "Bellary",
    "Bidar",
    "Gulbarga",
    "Yadgir",
    "Navi Mumbai",
    "Thane",
    "Nashik",
    "Aurangabad",
    "Amravati",
    "Nagpur",
    "Indore",
    "Bhopal",
    "Gwalior",
    "Jabalpur",
    "Ujjain",
    "Ratlam",
    "Dewas",
    "Satna",
    "Rewa",
    "Sagar",
    "Chhatarpur",
    "Panna",
    "Tikamgarh",
    "Damoh","wasim","sagar","chhatarpur","panna","tikamgarh","damoh",
    "washington","new york","los angeles","chicago","houston","phoenix","philadelphia","san antonio","san diego","dallas","san jose",
    "london","birmingham","manchester","leeds","glasgow","sheffield","bristol","liverpool","edinburgh","cardiff",
    "tokyo","yokohama","osaka","nagoya","sapporo","kobe","kyoto","fukuoka","kawasaki","saitama",
    "dubai","abudhabi","sharjah","ajman","umm al-qarain","ras al-khaimah","fujairah","al ain","khorfakkan","kalba",
    "singapore","jurong","woodlands","pasir ris","sengkang","yishun","bishan","toa payoh","bukit timah","clementi",
    "cairo","giza","alexandria","shubra el-kheima","port said","suez","el mahalla el kubra","el mansoura","tanta","aswan",
    "lagos","ikeja","badagry","oshodi","lekki","surulere","ajegunle","ebute metta","festac town","victoria island",
    "johannesburg","sandton","soweto","roodepoort","alexandra","germiston","boksburg","benoni","krugersdorp","midrand","springs",
    "nairobi","westlands","langata","embakasi","kasarani","dagoretti","ruai","komarock","kibera","makadara","starehe" ,
    "buenos aires","la plata","mar del plata","rosario","cordoba","mendoza","san miguel de tucuman","resistencia","santa fe","corrientes",
    "rio de janeiro","niteroi","petropolis","duque de caxias","nova iguacu","campo grande","sao goncalo","santos","caxias do sul","sergipe",
    "sao paulo","campinas","guarulhos","santo andre","osasco","sorocaba","ribeirao preto","mogi das cruzes","diadema","carapicuiba",
    "mexico city","ecatepec","guadalajara","puebla","juarez","tijuana","leon","zapopan","monterrey","nezahualcoyotl"        ,
    
]

success_count = 0

for city in cities:

    try:

        print(f"Fetching {city}...")

        raw_data = extract_weather(city)

        transformed_data = transform_weather_data(
            raw_data
        )

        load_weather_data(
            transformed_data
        )

        success_count += 1

        print(
            f"✅ Stored {city}"
        )

    except Exception as e:

        print(
            f"❌ Failed {city}: {e}"
        )

print(
    f"\nTotal Cities Stored: {success_count}"
)