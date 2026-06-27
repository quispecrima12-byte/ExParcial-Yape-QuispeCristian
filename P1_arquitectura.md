# EVALUACIÓN PARCIAL — BIG DATA
## Parte A — Diseño y Arquitectura

**Curso:** DD283 - Big Data  
**Ciclo:** VIII - Semestre 2026-1  
**Docente:** Mg. Rubén Quispe Llacctarimay  
**Estudiante:** [Tus Apellidos y Nombres]  
**Código:** [Tu Código]  
**Fecha de entrega:** [Fecha de hoy]

## PREGUNTA 1 — Arquitectura Big Data de Yape

### 1.1 Tabla de Arquitectura

| Componente del sistema | Tecnología elegida | Tipo BD/Herramienta | Por qué esta tecnología para Yape (2 líneas) |
|------------------------|-------------------|--------------------|--------------------------------------------|
| Core de pagos (3.2M transacciones/día, no puede perder dinero) | **PostgreSQL con replicación síncrona** | **Relacional (SQL)** | Ofrece **ACID** estricto, fundamental para la consistencia del dinero, y su replicación síncrona garantiza **durabilidad** ante caídas, evitando pérdidas de transacciones. |
| Sesiones de login activo (15M usuarios, expira en 30 min) | **Redis** | **In-Memory (Key-Value Store)** | Su velocidad en memoria es ideal para manejar 15M de sesiones con expiración (TTL), y su estructura de datos simple permite verificar tokens de forma ultrarrápida (<1ms). |
| Perfil del comerciante (bodega, restaurante, taxi — atributos distintos) | **MongoDB** | **NoSQL (Documental)** | Su esquema flexible permite almacenar perfiles con atributos muy variables (horarios, categorías, flota) sin necesidad de costosas migraciones de esquema, adaptándose a los 1.3M de comercios. |
| Historial de transacciones para análisis (18 TB/año) | **Delta Lake en Databricks** | **Almacenamiento en formato abierto (Parquet)** | Sobre S3/ADLS, ofrece un **data lakehouse** que unifica lo mejor del data warehouse (rendimiento ACID) y del data lake (escalabilidad), permitiendo consultas históricas a bajo costo y con soporte para streaming. |
| Red de detección de fraude (ciclo A→B→C→A en < 5 min) | **Apache Flink** | **Procesamiento de Streams (Estado)** | Ofrece **procesamiento de eventos con estado y baja latencia**, perfecto para ejecutar reglas complejas y ventanas temporales (A→B→C→A) en tiempo real, cumpliendo la ventana de < 5 minutos. |
| Dashboard ejecutivo (top 10 distritos, actualización diaria) | **Apache Superset** sobre **PostgreSQL/Redshift** | **BI / Almacén Agregado** | Se conecta directamente a una capa de datos **agregados diariamente** (en un esquema en estrella), ofreciendo dashboards interactivos y rápidos sin impactar el rendimiento del sistema transaccional. |

---

### 1.2 Teorema CAP

| Componente | Combinación CAP | Propiedad sacrificada | ¿Por qué ese sacrificio es correcto o incorrecto para este caso? |
|------------|----------------|----------------------|----------------------------------------------------------------|
| Core de pagos (débito/crédito de saldos) | **CP** | **A (Disponibilidad)** | **Es correcto** para este caso. En un core de pagos, la **consistencia** (no duplicar ni perder dinero) y la **tolerancia a particiones** (manejar caídas de red entre réplicas) son críticas. Sacrificar disponibilidad significa que, ante un problema de red, el sistema puede **rechazar transacciones** (estado "no disponible") en lugar de procesarlas de forma inconsistente, protegiendo la integridad financiera. Esto es aceptable porque es preferible que un pago no se procese a que se procese incorrectamente. |
| Historial "mis últimas 50 transacciones" | **AP** | **C (Consistencia)** | **Es correcto** para este caso. Este servicio necesita alta disponibilidad para que millones de usuarios vean su historial inmediato. Sacrificar consistencia **eventual** (vs. fuerte) significa que, tras una partición de red, una réplica podría devolver datos ligeramente desactualizados (por pocos segundos), pero el sistema sigue respondiendo. Esto es **aceptable** porque una demora de 2-3 segundos en mostrar la última transacción es un problema menor en comparación con que el servicio se caiga por completo. |

---

### 1.3

a) Limitación de Oracle que resuelve CockroachDB al escalar de 15M a 50M usuarios:
Oracle escala verticalmente (más CPU/RAM en un solo servidor), lo que tiene límite físico y costo exponencial. CockroachDB escala horizontalmente mediante sharding automático de rangos (reparte datos entre nodos). Al agregar nodos, la capacidad de transacciones crece linealmente, permitiendo pasar de 15M a 50M usuarios sin rediseñar la arquitectura.
b) ¿Por qué MongoDB NO puede reemplazar a Oracle para el procesamiento de pagos aunque también escala horizontalmente?
MongoDB es un sistema AP (Availability + Partition Tolerance) por defecto sacrifica consistencia fuerte ante particiones. En pagos, se necesita ACID transaccional con serializable isolation y garantía de que un débito no se duplique. MongoDB ofrece transacciones multi-documento recién desde versión 4.0, pero su modelo de consistencia eventual es inaceptable para un core financiero donde cada centavo debe cuadrar al segundo. CockroachDB, en cambio, es CP y usa Raft + MVCC para garantizar consistencia fuerte.
c) Mecanismo técnico que usa CockroachDB para mantener ACID en múltiples nodos distribuidos:
Raft consensus algorithm (protocolo de consenso distribuido) específicamente, usa Raft para replicar síncronamente cada escritura en un quórum de nodos antes de confirmar al cliente, garantizando durabilidad y consistencia incluso si nodos caen.

P3

a) ¿Cuándo usarías MongoDB en Docker en lugar de MongoDB Atlas para el equipo de Yape?
Usaría MongoDB en Docker principalmente para el desarrollo local de los ingenieros de Yape. Permite probar nuevas funcionalidades sin afectar la base de datos real, ejecutar pruebas unitarias en pipelines CI/CD, experimentar con nuevas versiones de MongoDB sin riesgos, y reducir costos al no consumir los créditos del tier gratuito de Atlas. También es útil en entornos sin conexión a internet o con conectividad limitada.
b) ¿Qué ventaja tiene Atlas M0 sobre el contenedor Docker para el contexto universitario?
Atlas M0 es superior para el contexto universitario porque no requiere instalación (solo navegador), permite colaboración entre estudiantes y profesores desde cualquier lugar, los datos persisten aunque se apague la computadora, proporciona dashboards de monitoreo integrados, funciona en cualquier sistema operativo y enseña a los estudiantes a trabajar con bases de datos en la nube, una habilidad fundamental en la industria actual.
c) ¿Qué sucede con los datos del contenedor Docker si ejecutas `docker stop yape-mongo-local` y  luego `docker rm yape-mongo-local`? ¿Y con los datos de Atlas?
Con Docker: 'docker stop' solo detiene el contenedor pero los datos permanecen. 'docker rm' elimina el contenedor y con él TODOS los datos se pierden permanentemente, a menos que se haya usado un volumen persistente (docker run -v). Con Atlas: los datos NO se ven afectados por comandos de Docker, permanecen seguros en la nube de MongoDB y solo se eliminan si se borran explícitamente desde la interfaz o con comandos de MongoDB.
