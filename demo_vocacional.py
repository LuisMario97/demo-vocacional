import streamlit as st
import pandas as pd

# 1. Configuración de la página
st.set_page_config(page_title="Evaluación Vocacional Pro", page_icon="🧩", layout="centered")

# 2. Base de datos de preguntas (Modelo RIASEC: 5 por categoría)
PREGUNTAS = [
    # Realista
    {"id": 1, "cat": "Realista", "texto": "Armar, reparar o dar mantenimiento a equipos electrónicos o mecánicos."},
    {"id": 2, "cat": "Realista", "texto": "Trabajar al aire libre, en campo o en contacto con plantas y animales."},
    {"id": 3, "cat": "Realista", "texto": "Operar maquinaria pesada o herramientas especializadas."},
    {"id": 4, "cat": "Realista", "texto": "Construir objetos físicos (carpintería, maquetas, ensamblaje)."},
    {"id": 5, "cat": "Realista", "texto": "Entender y manipular la estructura física de las cosas."},
    # Investigador
    {"id": 6, "cat": "Investigador", "texto": "Resolver problemas matemáticos complejos o crear modelos predictivos."},
    {"id": 7, "cat": "Investigador", "texto": "Realizar experimentos y documentar fenómenos científicos en un laboratorio."},
    {"id": 8, "cat": "Investigador", "texto": "Analizar grandes volúmenes de información para encontrar tendencias."},
    {"id": 9, "cat": "Investigador", "texto": "Leer e investigar sobre nuevos descubrimientos tecnológicos o médicos."},
    {"id": 10, "cat": "Investigador", "texto": "Programar software, diseñar algoritmos o automatizar procesos."},
    # Artístico
    {"id": 11, "cat": "Artístico", "texto": "Diseñar la identidad visual, logotipos o interfaces de una marca."},
    {"id": 12, "cat": "Artístico", "texto": "Redactar historias, guiones, artículos o poesía."},
    {"id": 13, "cat": "Artístico", "texto": "Tocar un instrumento musical, componer o producir audio."},
    {"id": 14, "cat": "Artístico", "texto": "Expresar ideas a través del dibujo, la ilustración o la fotografía."},
    {"id": 15, "cat": "Artístico", "texto": "Participar en teatro, actuación o producciones audiovisuales."},
    # Social
    {"id": 16, "cat": "Social", "texto": "Diseñar planes de estudio y enseñar conceptos a otras personas."},
    {"id": 17, "cat": "Social", "texto": "Escuchar problemas personales y brindar apoyo psicológico o emocional."},
    {"id": 18, "cat": "Social", "texto": "Brindar cuidados médicos o de rehabilitación a pacientes."},
    {"id": 19, "cat": "Social", "texto": "Organizar actividades de integración y desarrollo humano para grupos."},
    {"id": 20, "cat": "Social", "texto": "Orientar y defender a personas en situaciones vulnerables."},
    # Emprendedor
    {"id": 21, "cat": "Emprendedor", "texto": "Dirigir un equipo de trabajo para alcanzar objetivos de rentabilidad."},
    {"id": 22, "cat": "Emprendedor", "texto": "Fundar, estructurar y administrar mi propio negocio."},
    {"id": 23, "cat": "Emprendedor", "texto": "Persuadir a otras personas, debatir o negociar contratos."},
    {"id": 24, "cat": "Emprendedor", "texto": "Tomar decisiones financieras que impliquen riesgos calculados."},
    {"id": 25, "cat": "Emprendedor", "texto": "Diseñar estrategias de ventas o campañas de marketing."},
    # Convencional
    {"id": 26, "cat": "Convencional", "texto": "Auditar documentos y asegurar que se cumplan las normativas legales."},
    {"id": 27, "cat": "Convencional", "texto": "Llevar el control exacto de presupuestos, nóminas o contabilidad."},
    {"id": 28, "cat": "Convencional", "texto": "Administrar bases de datos estructuradas garantizando que no haya errores."},
    {"id": 29, "cat": "Convencional", "texto": "Optimizar procesos administrativos paso a paso."},
    {"id": 30, "cat": "Convencional", "texto": "Revisar contratos y textos con alto nivel de detalle buscando inconsistencias."}
]

# 3. Inicializar variables de estado de la sesión
if "paso" not in st.session_state:
    st.session_state.paso = "registro"  # Pasos: registro -> examen -> resultados
if "pregunta_actual" not in st.session_state:
    st.session_state.pregunta_actual = 0
if "respuestas" not in st.session_state:
    st.session_state.respuestas = []
if "nombre_usuario" not in st.session_state:
    st.session_state.nombre_usuario = ""

# --- PASO 1: REGISTRO ---
if st.session_state.paso == "registro":
    st.title("🎓 Sistema de Orientación Vocacional")
    st.write("Bienvenido al prototipo digital. Por favor, ingresa tus datos para comenzar.")
    
    nombre = st.text_input("Nombre completo:", placeholder="Ej. Juan Pérez")
    
    if st.button("Iniciar Examen", type="primary"):
        if nombre.strip():
            st.session_state.nombre_usuario = nombre
            st.session_state.paso = "examen"
            st.rerun()
        else:
            st.warning("Por favor, introduce tu nombre para continuar.")

# --- PASO 2: EXAMEN PREGUNTA POR PREGUNTA ---
elif st.session_state.paso == "examen":
    total_preguntas = len(PREGUNTAS)
    idx = st.session_state.pregunta_actual
    
    # Barra de progreso visual
    progreso = idx / total_preguntas
    st.progress(progreso)
    st.caption(f"Pregunta {idx + 1} de {total_preguntas}")
    
    st.subheader("¿Qué tanto te interesaría realizar la siguiente actividad?")
    st.info(f"**{PREGUNTAS[idx]['texto']}**")
    
    st.write("Selecciona una opción:")
    
    # Crear 5 columnas para los botones horizontales de la Escala Likert
    col1, col2, col3, col4, col5 = st.columns(5)
    
    opciones = [
        {"valor": 1, "label": "1️⃣\nNada", "col": col1},
        {"valor": 2, "label": "2️⃣\nPoco", "col": col2},
        {"valor": 3, "label": "3️⃣\nNeutral", "col": col3},
        {"valor": 4, "label": "4️⃣\nAlgo", "col": col4},
        {"valor": 5, "label": "5️⃣\nMucho", "col": col5}
    ]
    
    for opc in opciones:
        with opc["col"]:
            # Si se presiona el botón, guardamos la respuesta y avanzamos
            if st.button(opc["label"], use_container_width=True, key=f"btn_{idx}_{opc['valor']}"):
                # Guardar respuesta con su categoría asociada
                st.session_state.respuestas.append({
                    "categoria": PREGUNTAS[idx]["cat"],
                    "puntaje": opc["valor"]
                })
                
                # Avanzar a la siguiente pregunta o terminar
                if st.session_state.pregunta_actual + 1 < total_preguntas:
                    st.session_state.pregunta_actual += 1
                else:
                    st.session_state.paso = "resultados"
                st.rerun()

# --- PASO 3: RESULTADOS EN VIVO ---
elif st.session_state.paso == "resultados":
    st.title("📊 Tus Resultados Vocacionales")
    st.subheader(f"¡Felicidades, {st.session_state.nombre_usuario}!")
    st.write("Basado en tus respuestas, este es el desglose de tus intereses dominantes:")
    
    # Convertir las respuestas guardadas en un DataFrame para procesarlas
    df_resp = pd.DataFrame(st.session_state.respuestas)
    
    # Agrupar por categoría y sumar los puntajes
    df_resultado = df_resp.groupby("categoria")["puntaje"].sum().reset_index()
    
    # Convertir a porcentaje (Puntaje máximo por categoría es 25 puntos [5 preguntas * 5])
    df_resultado["Porcentaje de Afinidad"] = (df_resultado["puntaje"] / 25) * 100
    df_resultado.set_index("categoria", inplace=True)
    
    # Gráfica interactiva
    st.bar_chart(df_resultado["Porcentaje de Afinidad"], color="#2E7D32")
    
    # Mostrar el perfil principal
    perfil_top = df_resultado["Porcentaje de Afinidad"].idxmax()
    st.success(f"💡 Tu perfil predominante es: **{perfil_top}**")
    
    # Botón para reiniciar el demo si quieren probar otra vez
    if st.button("Reiniciar Test"):
        st.session_state.paso = "registro"
        st.session_state.pregunta_actual = 0
        st.session_state.respuestas = []
        st.session_state.nombre_usuario = ""
        st.rerun()