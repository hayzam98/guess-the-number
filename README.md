# 🎲 Guess the Number

Simple number guessing game with REST API built with FastAPI and MySQL.

## 🚀 Quick Start


### Prerequisites
- Python 3.8+
- MySQL 8.0+


### Installation
```bash
# Clone repository
git clone https://github.com/hayzam98/guess-the-number.git
cd guess-the-number

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```


### MySQL Setup

1. **Create database and user** (in MySQL Workbench):
```sql
CREATE DATABASE guess_game CHARACTER SET utf8mb4;

CREATE USER 'game_user'@'localhost' IDENTIFIED BY 'YourPassword123!';
GRANT ALL PRIVILEGES ON guess_game.* TO 'game_user'@'localhost';
FLUSH PRIVILEGES;
```

2. **Configure environment** - Create `.env` file:
```env
DATABASE_URL=mysql+pymysql://game_user:YourPassword123!@localhost:3306/guess_game
```

3. **Initialize database**:
```bash
python init_database.py
```


## 🎮 Usage

### Option 1: CLI Version (Basic)
```bash
python src/game.py
```
**Example gameplay:**
```
Guess the number between 1 and 10!
Your guess: 5
Higher...
Your guess: 7
Lower...
Your guess: 6
Correct! You got it in 3 attempts
```
**Note:** This version does NOT save to database.


### Option 2: REST API
Start the API server:
```bash
uvicorn src.api:app --reload
```

The API will be available at: `http://localhost:8000`
Access interactive documentation: `http://localhost:8000/docs`


### Option 3: Interactive Game with API (Recommended)
This option provides the best gaming experience with automatic database storage.

**Terminal 1 - Start the API:**
```bash
uvicorn src.api:app --reload
```

**Terminal 2 - Play the game:**
```bash
python play_api.py
```

**Example gameplay:**
```
============================================================
           🎲 GUESS THE NUMBER GAME 🎲
============================================================

🎲 Creating new game...
✅ Guess between 1 and 10
📋 Game ID: 1234

🔢 Your guess (or 'q' to quit): 5
❌ Try HIGHER! (Attempt #1)
🔢 Your guess (or 'q' to quit): 8
❌ Try LOWER! (Attempt #2)
🔢 Your guess (or 'q' to quit): 7

🎉 Correct! You won in 3 attempts!
✅ Game saved to database!
```

**✅ Games played this way (option 2 and option 3) are automatically saved to MySQL!**


## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/game/new` | Create new game |
| POST | `/game/guess` | Make a guess |
| GET | `/game/stats` | Get statistics |
| GET | `/game/history` | Get game history |

### Example Usage

**Create game:**
```bash
curl -X POST "http://localhost:8000/game/new" \
  -H "Content-Type: application/json" \
  -d '{"min_num": 1, "max_num": 10}'
```

**Make guess:**
```bash
curl -X POST "http://localhost:8000/game/guess" \
  -H "Content-Type: application/json" \
  -d '{"game_id": "1234", "number": 5}'
```


## 🛠️ Tech Stack

- **FastAPI** 0.128.0 - Web framework
- **SQLAlchemy** 2.0.45 - ORM
- **MySQL** 8.0+ - Database
- **PyMySQL** 1.1.0 - MySQL driver
- **Cryptography** 44.0.0 - MySQL auth


## 📝 License

MIT License

## 👤 Author

Hayzam Adan - [@hayzam98](https://github.com/hayzam98)
