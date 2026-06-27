# ============================================================
# CONECTAR A MONGODB EN DOCKER (desde tu PC)
# ============================================================

from pymongo import MongoClient

# Conexión al contenedor Docker
client_docker = MongoClient(
    "mongodb://admin:yape2026@localhost:27017/",
    authSource="admin"
)

db_local = client_docker["yape_local"]
col_local = db_local["comerciantes_test"]

# Limpiar colección si existe
col_local.delete_many({})

# Insertar comerciante de prueba
resultado = col_local.insert_one({
    "nombre_comercio": "Bodega Test Docker",
    "tipo": "bodega",
    "distrito": "Lima",
    "monto_mensual_soles": 1500.00,
    "yape_activo": True,
    "entorno": "docker_local"
})

print("="*50)
print("✅ CONEXIÓN A MONGODB EN DOCKER")
print("="*50)

# Verificar que se guardó
doc = col_local.find_one({"nombre_comercio": "Bodega Test Docker"})
if doc:
    print(f"📄 Documento guardado:")
    print(f"   Nombre:   {doc['nombre_comercio']}")
    print(f"   Entorno:  {doc['entorno']}")
    print(f"   Distrito: {doc['distrito']}")
    print(f"   Monto:    S/{doc['monto_mensual_soles']:,.2f}")
    print(f"   ID:       {doc['_id']}")
else:
    print("❌ No se encontró el documento")

# Mostrar todos los documentos
total = col_local.count_documents({})
print(f"\n📊 Total documentos en Docker: {total}")

# Mostrar todos los documentos
print("\n📋 Lista completa de documentos:")
for doc in col_local.find({}):
    print(f"   - {doc['nombre_comercio']} ({doc['tipo']}) - Entorno: {doc['entorno']}")

print("="*50)
print("✅ Conexión a Docker completada exitosamente")