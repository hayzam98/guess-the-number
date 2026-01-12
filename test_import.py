print("=" * 70)
print("TEST DE IMPORTACIÓN")
print("=" * 70)

print("\n1️⃣ Cargando dotenv directamente...")
from dotenv import load_dotenv
load_dotenv()

print("2️⃣ Verificando DATABASE_URL...")
import os
db_url = os.getenv("DATABASE_URL")
print(f"   DATABASE_URL: {db_url}")

print("\n3️⃣ Intentando importar src.database...")
try:
    from src.database import init_db, engine
    print("   ✅ Importación exitosa!")
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 70)