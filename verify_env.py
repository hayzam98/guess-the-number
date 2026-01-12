import os
from pathlib import Path
from dotenv import load_dotenv

print("=" * 70)
print("DIAGNÓSTICO DE CONFIGURACIÓN")
print("=" * 70)

# 1. Directorio actual
current_dir = os.getcwd()
print(f"\n📁 Directorio actual: {current_dir}")

# 2. Verificar si .env existe
env_file = Path('.env')
print(f"\n🔍 Buscando archivo .env...")
print(f"📍 Ruta esperada: {env_file.absolute()}")

if env_file.exists():
    print("✅ Archivo .env ENCONTRADO")
    
    # Mostrar tamaño
    size = env_file.stat().st_size
    print(f"📊 Tamaño: {size} bytes")
    
    # Mostrar contenido
    with open('.env', 'r', encoding='utf-8') as f:
        content = f.read()
    print(f"\n📄 Contenido del archivo .env:")
    print("-" * 70)
    print(content)
    print("-" * 70)
    
else:
    print("❌ Archivo .env NO ENCONTRADO")
    print("\n🔨 Creando archivo .env automáticamente...")
    
    with open('.env', 'w', encoding='utf-8') as f:
        f.write('DATABASE_URL=mysql+pymysql://game_user:GamePass123!@localhost:3306/guess_game\n')
    
    print("✅ Archivo .env creado exitosamente")

# 3. Cargar variables de entorno
print("\n🔄 Cargando variables de entorno con dotenv...")
load_dotenv()

# 4. Verificar DATABASE_URL
db_url = os.getenv("DATABASE_URL")
if db_url:
    print("✅ DATABASE_URL cargada correctamente")
    
    # Mostrar info (ocultando contraseña)
    parts = db_url.split('@')
    user_info = parts[0].split('://')[1].split(':')
    user = user_info[0]
    host_db = parts[1] if len(parts) > 1 else "N/A"
    
    print(f"\n📊 Detalles de conexión:")
    print(f"   👤 Usuario: {user}")
    print(f"   🌐 Host: {host_db.split('/')[0]}")
    print(f"   🗄️  Base de datos: {host_db.split('/')[-1]}")
else:
    print("❌ DATABASE_URL NO se pudo cargar")
    print("\n🔍 Variables de entorno disponibles:")
    for key in sorted(os.environ.keys()):
        if 'PATH' not in key and 'PS1' not in key:
            print(f"   - {key}")

print("\n" + "=" * 70)
print("FIN DEL DIAGNÓSTICO")
print("=" * 70)

input("\n👉 Presiona Enter para cerrar...")
