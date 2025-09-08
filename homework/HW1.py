import requests

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "mmt", 
    "first_name": "Manan",
    "last_name": "Thakore",
    "github_username": "mananthakore",  
    "discord_username": "manan05767",   
    "favorite_cartoon": "Avatar: The Last Airbender",
    "favorite_language": "Python",
    "movie_or_game_or_book": "Interstellar",
    "section": "103"
}

try:
    response = requests.post(url, json=data)

    print("Status:", response.status_code)
    print("Response:", response.text)

    if response.status_code != 200:
        print("Error: Something went wrong with the request.")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
