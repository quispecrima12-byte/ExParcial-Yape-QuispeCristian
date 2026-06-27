# ============================================================
# conectar_docker.py - Conectar a MongoDB en Docker
# ============================================================

from pymongo import MongoClient
import sys

print("="*60)
print("🐳 CONECTANDO A MONGODB EN DOCKER DESDE VS CODE")
print("="*60)

try:
    # 1. Conectar a MongoDB en Docker
    print("\n1️⃣ Conectando a MongoDB en Docker...")
    
    # La conexión usa localhost porque el contenedor mapea el puerto 27017
    client = MongoClient(
        "mongodb://admin:yape2026@localhost:27017/",
        authSource="admin",
        serverSelectionTimeoutMS=5000  # 5 segundos de timeout
    )
    
    # Verificar conexión con ping
    client.admin.command('ping')
    print("   ✅ Conexión exitosa a MongoDB en Docker!")
    
    # 2. Seleccionar base de datos y colección
    db = client["yape_local"]
    coleccion = db["comerciantes_test"]
    print(f"   📊 Base de datos: {db.name}")
    print(f"   📁 Colección: {coleccion.name}")
    
    # 3. Limpiar datos anteriores (opcional)
    resultado = coleccion.delete_many({})
    print(f"   🗑️ Eliminados: {resultado.deleted_count} documentos anteriores")
    
    # 4. Insertar documento de prueba
    print("\n2️⃣ Insertando documento de prueba...")
    documento = {
        "nombre_comercio": "Bodega Test Docker",
        "tipo": "bodega",
        "distrito": "Lima",
        "monto_mensual_soles": 1500.00,
        "yape_activo": True,
        "entorno": "docker_local"
    }
    
    resultado = coleccion.insert_one(documento)
    print(f"   ✅ Documento insertado con ID: {resultado.inserted_id}")
    
    # 5. Verificar que se guardó
    print("\n3️⃣ Verificando documento guardado...")
    doc = coleccion.find_one({"nombre_comercio": "Bodega Test Docker"})
    
    if doc:
        print("   ✅ Documento encontrado:")
        print(f"      Nombre: {doc['nombre_comercio']}")
        print(f"      Tipo: {doc['tipo']}")
        print(f"      Distrito: {doc['distrito']}")
        print(f"      Monto mensual: S/{doc['monto_mensual_soles']:,.2f}")
        print(f"      Yape activo: {'✅ Si' if doc['yape_activo'] else '❌ No'}")
        print(f"      Entorno: {doc['entorno']}")
        print(f"      ID: {doc['_id']}")
    else:
        print("   ❌ No se encontró el documento")
        sys.exit(1)
    
    # 6. Mostrar todos los documentos
    total = coleccion.count_documents({})
    print(f"\n📊 Total documentos en la colección: {total}")
    
    # 7. Insertar más documentos de ejemplo
    print("\n4️⃣ Insertando más documentos de ejemplo...")
    mas_documentos = [
        {
            "nombre_comercio": "Restaurante El Buen Sabor",
            "tipo": "restaurante",
            "distrito": "Miraflores",
            "monto_mensual_soles": 8500.00,
            "yape_activo": True,
            "entorno": "docker_local"
        },
        {
            "nombre_comercio": "Farmacia Salud Total",
            "tipo": "farmacia",
            "distrito": "San Isidro",
            "monto_mensual_soles": 12000.00,
            "yape_activo": True,
            "entorno": "docker_local"
        }
    ]
    
    resultado = coleccion.insert_many(mas_documentos)
    print(f"   ✅ Insertados {len(resultado.inserted_ids)} documentos adicionales")
    
    # 8. Resumen final
    total_final = coleccion.count_documents({})
    print(f"\n📊 Total final de documentos: {total_final}")
    
    print("\n📋 Lista completa de documentos:")
    for i, doc in enumerate(coleccion.find({}), 1):
        print(f"   {i}. {doc['nombre_comercio']} ({doc['tipo']}) - S/{doc['monto_mensual_soles']:,.2f}")
    
    print("\n" + "="*60)
    print("✅ CONEXIÓN EXITOSA - MONGODB EN DOCKER FUNCIONA")
    print("💡 Ahora puedes usar MongoDB Compass para ver los datos")
    print("   URL: mongodb://admin:yape2026@localhost:27017/")
    print("="*60)
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\n🔍 POSIBLES CAUSAS:")
    print("1. Docker Desktop no está corriendo")
    print("2. El contenedor no está activo (docker ps)")
    print("3. El puerto 27017 no está disponible")
    print("4. Las credenciales son incorrectas")
    print("\n🔧 SOLUCIÓN RÁPIDA:")
    print("1. Abre Docker Desktop y verifica que está corriendo")
    print("2. Ejecuta en la terminal:")
    print("   docker ps")
    print("3. Si no ves el contenedor, ejecuta:")
    print("   docker run -d --name yape-mongo-local -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=yape2026 mongo:7.0")
    print("4. Vuelve a ejecutar este script")

print("="*60)