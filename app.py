import streamlit as st

st.set_page_config(page_title="Noticiero Gamer IA - Omar", page_icon="🎮")
st.title("🎮 Noticiero Gamer IA")
st.write("Hecha por Omar - Sin pagar ni un peso")

tema = st.text_input("1. ¿De qué es la noticia de hoy?", placeholder="Ej: GTA VI actualización, Spyro regresa")
noticia1 = st.text_input("Noticia 1", placeholder="Ej: BlizzCon cancelada")
noticia2 = st.text_input("Noticia 2", placeholder="Ej: Spyro regresa")
noticia3 = st.text_input("Noticia 3", placeholder="Ej: Silver Palace")

if st.button("🔥 GENERAR MI VIDEO"):
    if tema:
        st.success("¡Listo! Copia esto:")
        st.subheader("📜 GUION PARA TU AVATAR")
        st.code(f"""
[0-5 seg] HOOK:
¡Hoy hay noticias que nadie esperaba! {noticia1}, {noticia2} y {noticia3}. ¡Vamos con todo!

[6-20 seg] NOTICIA 1:
Empezamos fuerte con {noticia1}. Esto tiene a todos en alerta.

[21-35 seg] NOTICIA 2:
Y hablando de regresos... {noticia2}. Si esto es real, es de lo más grande del año.

[36-50 seg] NOTICIA 3:
Y cerramos con {noticia3}. Diciembre viene cargado.

[51-55 seg] CIERRE:
¿Cuál noticia te emocionó más? Te leo en comentarios y nos vemos mañana.
""")
        st.subheader("🎨 PROMPTS PARA IMÁGENES")
        st.code(f"""
Miniatura: Ciudad gamer neón al atardecer, {tema}, estilo ilustración vibrante para YouTube, sin logos
Fondo 1: Ilustración de {noticia1}, estilo videojuego, sin logos
Fondo 2: Ilustración de {noticia2}, estilo videojuego, sin logos
Fondo 3: Ilustración de {noticia3}, estilo videojuego, sin logos
""")
        st.subheader("🖼️ TEXTO PARA MINIATURA")
        st.code(f"{tema.upper()} 😱")
    else:
        st.warning("Escribe primero el tema")
