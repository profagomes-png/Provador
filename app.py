import streamlit as st
from PIL import Image

st.set_page_config(page_title="Provador Virtual Simples", layout="wide")

st.title("👕 Provador Virtual Simples")
st.write(
    "Carrega uma foto de corpo inteiro e escolhe/envia peças de roupa "
    "(preferencialmente em **PNG com fundo transparente**) para combinar por cima."
)

# --- Barra lateral: Upload da foto da pessoa ---
st.sidebar.header("1. Foto da Pessoa")
foto_pessoa_file = st.sidebar.file_uploader(
    "Envia a foto de corpo inteiro (JPG/PNG)", type=["png", "jpg", "jpeg"]
)

st.sidebar.header("2. Peças de Roupa (PNG)")
top_file = st.sidebar.file_uploader("Camisola / Casaco / Top", type=["png"])
bottom_file = st.sidebar.file_uploader("Calças / Saia", type=["png"])

def aplicar_peca(base_img, peca_file, largura_pct, pos_x_pct, pos_y_pct):
    """Redimensiona e cola a peça de roupa sobre a imagem base."""
    peca = Image.open(peca_file).convert("RGBA")
    bw, bh = base_img.size

    nova_largura = int(bw * (largura_pct / 100.0))
    proporcao = nova_largura / peca.width
    nova_altura = int(peca.height * proporcao)

    peca_redim = peca.resize((nova_largura, nova_altura), Image.Resampling.LANCZOS)

    x = int((bw - nova_largura) * (pos_x_pct / 100.0))
    y = int((bh - nova_altura) * (pos_y_pct / 100.0))

    camada = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    camada.paste(peca_redim, (x, y), peca_redim)
    return Image.alpha_composite(base_img, camada)

# --- Área principal ---
if foto_pessoa_file is not None:
    base = Image.open(foto_pessoa_file).convert("RGBA")

    col_ctrl, col_img = st.columns([1, 2])

    with col_ctrl:
        st.subheader("Ajustar Peças")

        if top_file is not None:
            st.markdown("**Parte de cima (Top/Camisola)**")
            top_w = st.slider("Largura (%)", 15, 100, 50, key="top_w")
            top_x = st.slider("Posição Horizontal (%)", 0, 100, 50, key="top_x")
            top_y = st.slider("Posição Vertical (%)", 0, 100, 22, key="top_y")
            base = aplicar_peca(base, top_file, top_w, top_x, top_y)

        if bottom_file is not None:
            st.markdown("**Parte de baixo (Calças/Saia)**")
            bot_w = st.slider("Largura (%)", 15, 100, 45, key="bot_w")
            bot_x = st.slider("Posição Horizontal (%)", 0, 100, 50, key="bot_x")
            bot_y = st.slider("Posição Vertical (%)", 0, 100, 55, key="bot_y")
            base = aplicar_peca(base, bottom_file, bot_w, bot_x, bot_y)

    with col_img:
        st.subheader("Pré-visualização")
        st.image(base, use_container_width=True)
else:
    st.info("👈 Começa por enviar uma foto de corpo inteiro na barra lateral.")
