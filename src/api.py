from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import func
from sqlalchemy.orm import Session
import random
from datetime import datetime
from typing import Dict

from src.database import get_db, GameRecord

app = FastAPI(title="Guess the Number API")

# Temporary storage (in memory)
active_games: Dict = {}

class NewGame(BaseModel):
    min_num: int = 1
    max_num: int = 10

class Guess(BaseModel):
    game_id: str
    number: int

@app.get("/")
def root():
    return {"message": "Welcome to Guess the Number API"}

@app.post("/game/new")
def create_game(config: NewGame, db: Session = Depends(get_db)):
    """Create a new game"""
    game_id = str(random.randint(1000, 9999))
    secret_number = random.randint(config.min_num, config.max_num)
    
    active_games[game_id] = {
        "secret_number": secret_number,
        "min": config.min_num,
        "max": config.max_num,
        "attempts": 0
    }
    
    return {
        "game_id": game_id, 
        "message": f"Guess between {config.min_num} and {config.max_num}"
    }

@app.post("/game/guess")
def make_guess(guess: Guess, db: Session = Depends(get_db)):
    """Make a guess"""
    if guess.game_id not in active_games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = active_games[guess.game_id]
    game["attempts"] += 1
    
    won = False
    result = ""
    
    if guess.number < game["secret_number"]:
        result = "higher"
    elif guess.number > game["secret_number"]:
        result = "lower"
    else:
        result = "correct"
        won = True
        
        # Save to database when game is won
        game_record = GameRecord(
            game_id=guess.game_id,
            min_range=game["min"],
            max_range=game["max"],
            attempts=game["attempts"],
            won=True,
            finished_at=datetime.now()
        )
        db.add(game_record)
        db.commit()
        
        # Remove from active games
        del active_games[guess.game_id]
    
    return {
        "result": result,
        "attempts": game["attempts"],
        "won": won
    }

@app.get("/game/stats")
def get_stats(db: Session = Depends(get_db)):
    """Get game statistics"""
    total_games = db.query(GameRecord).count()
    avg_attempts = db.query(GameRecord).with_entities(
        func.avg(GameRecord.attempts)
    ).scalar()
    
    return {
        "active_games": len(active_games),
        "total_completed": total_games,
        "average_attempts": round(avg_attempts, 2) if avg_attempts else 0
    }

@app.get("/game/history")
def get_history(db: Session = Depends(get_db), limit: int = 10):
    """Get game history"""
    games = db.query(GameRecord).order_by(
        GameRecord.created_at.desc()
    ).limit(limit).all()
    
    return {
        "games": [
            {
                "game_id": g.game_id,
                "attempts": g.attempts,
                "range": f"{g.min_range}-{g.max_range}",
                "created_at": g.created_at.isoformat()
            }
            for g in games
        ]
    }

