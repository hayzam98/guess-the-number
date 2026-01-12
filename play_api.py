import requests

BASE_URL = "http://127.0.0.1:8000"

def play_game():
    # Crear juego
    print("🎲 Creating new game...")
    response = requests.post(f"{BASE_URL}/game/new", json={
        "min_num": 1,
        "max_num": 10
    })
    
    if response.status_code != 200:
        print("❌ Error creating game")
        return
    
    game_data = response.json()
    game_id = game_data["game_id"]
    print(f"✅ {game_data['message']}")
    print(f"Game ID: {game_id}\n")
    
    # Jugar
    while True:
        try:
            guess = input("Your guess (or 'q' to quit): ")
            
            if guess.lower() == 'q':
                print("Thanks for playing!")
                break
            
            guess = int(guess)
            
            response = requests.post(f"{BASE_URL}/game/guess", json={
                "game_id": game_id,
                "number": guess
            })
            
            if response.status_code != 200:
                print("❌ Error:", response.json())
                continue
            
            result = response.json()
            
            if result["won"]:
                print(f"\n🎉 Correct! You won in {result['attempts']} attempts!")
                print("✅ Game saved to database!")
                break
            else:
                print(f"❌ {result['result'].capitalize()}! (Attempt {result['attempts']})")
                
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\nGame interrupted")
            break
        except requests.exceptions.ConnectionError:
            print("❌ API is not running! Start it with: uvicorn src.api:app --reload")
            break

if __name__ == "__main__":
    print("=" * 60)
    print("           🎲 GUESS THE NUMBER GAME 🎲")
    print("=" * 60)
    play_game()

