import streamlit as st
import streamlit.components.v1 as components
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(
    page_title="FotoRestore",
    page_icon="📸",
    layout="wide"
)

if "photo_bytes" not in st.session_state:
    st.session_state.photo_bytes = None

if "edited_image" not in st.session_state:
    st.session_state.edited_image = None

if "photo_name" not in st.session_state:
    st.session_state.photo_name = None

st.markdown("""
<style>
.stApp {
    background: #FAF8F5;
    color: #393432;
    font-size: 12px;
}

header[data-testid="stHeader"] {
    display: none !important;
    height: 0 !important;
}

[data-testid="stToolbar"],
#MainMenu,
footer {
    display: none !important;
}

.block-container {
    max-width: 1000px;
    padding: 0.35rem 1rem 0.7rem 1rem;
}

h1, .stMarkdown h1 {
    font-size: 1.35rem !important;
    color: #393432;
    margin-top: 0.2rem !important;
    margin-bottom: 0.35rem !important;
}

h2, .stMarkdown h2 {
    font-size: 1.1rem !important;
    color: #393432;
    margin-top: 0.35rem !important;
    margin-bottom: 0.3rem !important;
}

h3, .stMarkdown h3 {
    font-size: 0.95rem !important;
    color: #393432;
    margin-top: 0.3rem !important;
    margin-bottom: 0.25rem !important;
}

p, label {
    font-size: 11px !important;
    color: #77716D;
}

.stMarkdown {
    font-size: 11px;
}

section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #EFE5DF;
    min-width: 190px;
    max-width: 190px;
}

section[data-testid="stSidebar"] label {
    color: #514943 !important;
    font-size: 11px !important;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #817873;
    font-size: 10px !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #EFE5DF;
    margin: 0.45rem 0;
}

.logo {
    font-size: 18px;
    font-weight: 900;
    color: #393432;
    margin-bottom: 3px;
}

.logo span {
    color: #D9957D;
}

.hero-title {
    font-size: 24px;
    font-weight: 900;
    text-align: center;
    color: #393432;
    margin-bottom: 2px;
}

.hero-subtitle {
    text-align: center;
    font-size: 12px;
    color: #B9755D;
    font-weight: 600;
}

.hero-description {
    text-align: center;
    color: #817873;
    font-size: 10px;
    margin-bottom: 6px;
}

.section-title {
    font-size: 15px;
    font-weight: 800;
    color: #393432;
    margin-top: 6px;
    margin-bottom: 4px;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #EFE3DC;
    border-radius: 9px;
    padding: 7px 10px;
    margin-bottom: 5px;
    box-shadow: 0 2px 7px rgba(100, 70, 55, 0.04);
}

.feature-card {
    background: #FFFFFF;
    border: 1px solid #EFE3DC;
    border-radius: 8px;
    padding: 6px 5px;
    min-height: 72px;
    text-align: center;
    box-shadow: 0 2px 7px rgba(100, 70, 55, 0.04);
}

.feature-icon {
    font-size: 18px;
}

.feature-title {
    font-size: 10px;
    font-weight: bold;
    color: #514943;
    margin-top: 2px;
}

.feature-text {
    font-size: 9px;
    color: #8A817B;
    margin-top: 2px;
}

.stButton > button,
.stDownloadButton > button {
    background: #D9957D;
    color: white;
    border: 1px solid #D9957D;
    border-radius: 6px;
    padding: 4px 9px;
    font-weight: bold;
    font-size: 10px;
    min-height: 29px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #C98269;
    border: 1px solid #C98269;
    color: white;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    font-size: 11px !important;
}

.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    font-size: 11px !important;
}

.stSlider {
    padding-top: 0;
    padding-bottom: 0;
}

.stSlider label,
.stCheckbox label,
.stRadio label {
    font-size: 10px !important;
}

div[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #D9A18D;
    border-radius: 7px;
    padding: 2px 5px !important;
    font-size: 10px;
}

/* Ana sayfadaki fotoğraf yükleme alanını daha kompakt tut */
div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    min-height: 58px !important;
    height: 58px !important;
    padding: 6px 10px !important;
    gap: 8px !important;
}

div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] > div {
    gap: 8px !important;
}

div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] p {
    font-size: 10px !important;
    margin: 0 !important;
    line-height: 1.2 !important;
}

div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] svg {
    width: 18px !important;
    height: 18px !important;
}

div[data-testid="stFileUploader"] button {
    font-size: 10px !important;
    padding: 3px 7px !important;
    min-height: 28px !important;
}

div[data-testid="stImage"] {
    margin-bottom: 3px;
}

div[data-testid="stImage"] img {
    border-radius: 7px;
    max-height: 260px;
    object-fit: contain;
}

div[data-testid="stTabs"] button {
    color: #8E6658;
    font-size: 10px !important;
    padding: 4px 8px !important;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #B9755D;
    border-bottom-color: #D9957D;
}

div[data-testid="stAlert"] {
    border-radius: 7px;
    font-size: 10px;
    padding: 6px 9px;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.4rem;
}

hr {
    border-color: #EFE5DF;
    margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)


def load_photo():
    if st.session_state.photo_bytes is None:
        return None

    file_array = np.frombuffer(
        st.session_state.photo_bytes,
        dtype=np.uint8
    )

    image = cv2.imdecode(
        file_array,
        cv2.IMREAD_COLOR
    )

    if image is None:
        return None

    return cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )


def enhance_photo(original, brightness, contrast, saturation,
                  sharpness, denoise, use_clahe, clip_limit,
                  filter_type, rotation, flip):

    edited = original.copy()

    edited = cv2.convertScaleAbs(
        edited,
        alpha=contrast,
        beta=brightness
    )

    hsv = cv2.cvtColor(
        edited,
        cv2.COLOR_RGB2HSV
    ).astype(np.float32)

    hsv[:, :, 1] *= saturation

    hsv[:, :, 1] = np.clip(
        hsv[:, :, 1],
        0,
        255
    )

    edited = cv2.cvtColor(
        hsv.astype(np.uint8),
        cv2.COLOR_HSV2RGB
    )

    if use_clahe:
        lab = cv2.cvtColor(
            edited,
            cv2.COLOR_RGB2LAB
        )

        l_channel, a_channel, b_channel = cv2.split(lab)

        clahe = cv2.createCLAHE(
            clipLimit=clip_limit,
            tileGridSize=(8, 8)
        )

        l_channel = clahe.apply(l_channel)

        lab = cv2.merge([
            l_channel,
            a_channel,
            b_channel
        ])

        edited = cv2.cvtColor(
            lab,
            cv2.COLOR_LAB2RGB
        )

    if denoise > 0:
        edited = cv2.fastNlMeansDenoisingColored(
            edited,
            None,
            denoise,
            denoise,
            7,
            21
        )

    if sharpness > 0:
        blurred = cv2.GaussianBlur(
            edited,
            (0, 0),
            3
        )

        edited = cv2.addWeighted(
            edited,
            1 + sharpness,
            blurred,
            -sharpness,
            0
        )

    if filter_type == "Siyah Beyaz":
        gray = cv2.cvtColor(
            edited,
            cv2.COLOR_RGB2GRAY
        )

        edited = cv2.cvtColor(
            gray,
            cv2.COLOR_GRAY2RGB
        )

    elif filter_type == "Sepya":
        matrix = np.array([
            [0.393, 0.769, 0.189],
            [0.349, 0.686, 0.168],
            [0.272, 0.534, 0.131]
        ])

        edited = cv2.transform(
            edited,
            matrix
        )

        edited = np.clip(
            edited,
            0,
            255
        ).astype(np.uint8)

    elif filter_type == "Vintage":
        edited = cv2.convertScaleAbs(
            edited,
            alpha=0.8,
            beta=25
        )

    if rotation == "90 Derece":
        edited = cv2.rotate(
            edited,
            cv2.ROTATE_90_CLOCKWISE
        )

    elif rotation == "180 Derece":
        edited = cv2.rotate(
            edited,
            cv2.ROTATE_180
        )

    elif rotation == "270 Derece":
        edited = cv2.rotate(
            edited,
            cv2.ROTATE_90_COUNTERCLOCKWISE
        )

    if flip == "Yatay çevir":
        edited = cv2.flip(edited, 1)

    elif flip == "Dikey çevir":
        edited = cv2.flip(edited, 0)

    return edited



def apply_filter(image, filter_name):
    img = image.astype(np.float32).copy()

    if filter_name == "Canlı Renkler":
        hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV).astype(np.float32)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.45, 0, 255)
        hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.08, 0, 255)
        result = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    elif filter_name == "Siyah Beyaz":
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        result = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
        grain = np.random.default_rng(12).normal(0, 5, gray.shape)
        result = np.clip(result.astype(np.float32) + grain[:, :, None], 0, 255).astype(np.uint8)
    elif filter_name == "Sepya":
        matrix = np.array([[0.393, 0.769, 0.189], [0.349, 0.686, 0.168], [0.272, 0.534, 0.131]], dtype=np.float32)
        result = np.clip(img @ matrix.T, 0, 255).astype(np.uint8)
    elif filter_name == "Vintage":
        result = np.clip(img * np.array([1.08, 0.94, 0.78]) + 12, 0, 255)
        h, w = result.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w]
        mask = np.exp(-(((xx-w/2)**2)/(w*w*0.55) + ((yy-h/2)**2)/(h*h*0.55)))
        result = result * (0.78 + 0.22 * mask[:, :, None])
        result = np.clip(result, 0, 255).astype(np.uint8)
    elif filter_name == "Sıcak Ton":
        result = np.clip(img * np.array([1.12, 1.02, 0.88]) + [8, 3, 0], 0, 255).astype(np.uint8)
    elif filter_name == "Soğuk Ton":
        result = np.clip(img * np.array([0.88, 1.00, 1.14]) + [0, 2, 8], 0, 255).astype(np.uint8)
    elif filter_name == "Sinematik":
        lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
        l, a, b = cv2.split(lab)
        l = cv2.createCLAHE(clipLimit=1.8, tileGridSize=(8, 8)).apply(l)
        lab = cv2.merge([l, a, b])
        result = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB).astype(np.float32)
        result *= np.array([0.94, 1.02, 1.08])
        result = np.clip(result, 0, 255).astype(np.uint8)
        bar = max(2, result.shape[0] // 18)
        result[:bar] = 8
        result[-bar:] = 8
    elif filter_name == "Pastel":
        soft = cv2.GaussianBlur(image, (0, 0), 1.2).astype(np.float32)
        result = np.clip(0.72 * soft + 0.28 * img + 24, 0, 255).astype(np.uint8)
    elif filter_name == "Dramatik":
        result = cv2.convertScaleAbs(image, alpha=1.35, beta=-18)
        h, w = result.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w]
        radius = ((xx-w/2)**2/(w*w/4) + (yy-h/2)**2/(h*h/4))
        vignette = np.clip(1.12 - 0.42 * radius, 0.55, 1.0)
        result = np.clip(result.astype(np.float32) * vignette[:, :, None], 0, 255).astype(np.uint8)
    elif filter_name == "Parlak":
        glow = cv2.GaussianBlur(image, (0, 0), 13)
        result = cv2.addWeighted(image, 0.78, glow, 0.42, 8)
    elif filter_name == "Soluk":
        result = np.clip(img * 0.78 + 48, 0, 255).astype(np.uint8)
    elif filter_name == "Retro":
        base = np.clip(img * np.array([1.08, 0.94, 0.82]) + 8, 0, 255)
        rng = np.random.default_rng(21)
        grain = rng.normal(0, 9, image.shape[:2])
        result = np.clip(base + grain[:, :, None], 0, 255).astype(np.uint8)
        for i in range(5):
            x = int((i + 1) * result.shape[1] / 6)
            cv2.line(result, (x, 0), (min(x + 15, result.shape[1]-1), result.shape[0]-1), (220, 210, 190), 1)
    elif filter_name == "Mor Rüya":
        result = np.clip(img * np.array([1.08, 0.82, 1.18]) + [8, 0, 12], 0, 255).astype(np.uint8)
        glow = np.zeros_like(result)
        cv2.circle(glow, (result.shape[1]//2, result.shape[0]//3), max(20, min(result.shape[:2])//3), (80, 35, 110), -1)
        glow = cv2.GaussianBlur(glow, (0, 0), 35)
        result = cv2.addWeighted(result, 1, glow, 0.18, 0)
    elif filter_name == "Doğa":
        result = np.clip(img * np.array([0.94, 1.13, 0.92]) + [0, 5, 0], 0, 255).astype(np.uint8)
    elif filter_name == "Okyanus":
        result = np.clip(img * np.array([0.82, 1.08, 1.18]) + [0, 5, 12], 0, 255).astype(np.uint8)
    elif filter_name == "Çöl":
        result = np.clip(img * np.array([1.16, 1.04, 0.78]) + [10, 5, 0], 0, 255).astype(np.uint8)
    elif filter_name == "Gece":
        result = np.clip(img * np.array([0.72, 0.78, 1.22]), 0, 255).astype(np.uint8)
        hsv = cv2.cvtColor(result, cv2.COLOR_RGB2HSV)
        mask = cv2.inRange(hsv, np.array([0, 100, 150]), np.array([179, 255, 255]))
        neon = cv2.applyColorMap(mask, cv2.COLORMAP_PLASMA)
        neon = cv2.cvtColor(neon, cv2.COLOR_BGR2RGB)
        result = cv2.addWeighted(result, 0.82, neon, 0.18, 0)
    elif filter_name == "Portre":
        smooth = cv2.bilateralFilter(image, 9, 55, 55)
        result = cv2.addWeighted(image, 0.48, smooth, 0.52, 4)
    elif filter_name == "Yüksek Kontrast":
        result = cv2.convertScaleAbs(image, alpha=1.65, beta=-35)
    elif filter_name == "Eski Gazete":
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        gray = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 9)
        result = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
    else:
        result = image.copy()

    return np.clip(result, 0, 255).astype(np.uint8)


def apply_effect(image, effect_name, strength):
    amount = strength / 100.0
    img = image.astype(np.float32)
    h, w = image.shape[:2]

    if effect_name == "Glow":
        blurred = cv2.GaussianBlur(image, (0, 0), 12).astype(np.float32)
        result = img * (1 - 0.25 * amount) + blurred * (0.65 * amount)
    elif effect_name == "Vignette":
        y, x = np.ogrid[:h, :w]
        distance = ((x - w/2)**2 / (w/2)**2 + (y - h/2)**2 / (h/2)**2)
        mask = np.clip(1 - amount * 0.65 * distance, 0.25, 1)
        result = img * mask[:, :, None]
    elif effect_name == "Film Grain":
        rng = np.random.default_rng(42)
        noise = rng.normal(0, 22 * amount, (h, w, 1))
        result = img + noise
    elif effect_name == "Light Leak":
        y, x = np.mgrid[0:h, 0:w]
        leak = np.exp(-(((x - w*0.08)**2)/(w*w*0.08) + ((y-h*0.18)**2)/(h*h*0.55)))
        overlay = np.zeros_like(img)
        overlay[:, :, 0] = 255
        overlay[:, :, 1] = 125
        overlay[:, :, 2] = 45
        result = img * (1 - 0.45 * amount * leak[:, :, None]) + overlay * (0.45 * amount * leak[:, :, None])
    elif effect_name == "Glitch":
        result = image.copy()
        shift = max(1, int(w * 0.025 * amount))
        result[:, :, 0] = np.roll(image[:, :, 0], shift, axis=1)
        result[:, :, 2] = np.roll(image[:, :, 2], -shift, axis=1)
        if amount > 0.2:
            band_h = max(1, int(h * 0.025 * amount))
            y0 = int(h * 0.45)
            result[y0:y0+band_h] = np.roll(result[y0:y0+band_h], shift * 2, axis=1)
        result = result.astype(np.float32)
    elif effect_name == "Chromatic Aberration":
        shift = max(1, int(8 * amount))
        result = image.copy()
        result[:, :, 0] = np.roll(image[:, :, 0], shift, axis=1)
        result[:, :, 2] = np.roll(image[:, :, 2], -shift, axis=1)
        result = result.astype(np.float32)
    elif effect_name == "Bloom":
        bright = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        _, mask = cv2.threshold(bright, 185, 255, cv2.THRESH_BINARY)
        light = cv2.bitwise_and(image, image, mask=mask)
        bloom = cv2.GaussianBlur(light, (0, 0), 18).astype(np.float32)
        result = img + bloom * (0.85 * amount)
    elif effect_name == "Noise":
        rng = np.random.default_rng(7)
        noise = rng.normal(0, 35 * amount, image.shape)
        result = img + noise
    else:
        result = img

    return np.clip(result, 0, 255).astype(np.uint8)

def show_download(image, filename="fotorestore_result.png"):
    success, encoded = cv2.imencode(
        ".png",
        cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    )

    if success:
        st.download_button(
            "📥 Düzenlenmiş Fotoğrafı İndir",
            data=encoded.tobytes(),
            file_name=filename,
            mime="image/png"
        )


st.sidebar.markdown("""
<div style="text-align:center; padding:5px 0;">
    <div style="font-size:28px;">📸</div>
    <div class="logo">Foto<span>Restore</span></div>
    <div style="color:#8A817B; font-size:9px;">
        Fotoğraflarınıza Yeniden Hayat Verin
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVİGASYON",
    [
        "🏠 Ana Sayfa",
        "🎨 Fotoğraf Filtreleri",
        "✨ Özel Efektler",
        "✨ Fotoğraf İyileştirme",
        "🖼️ Görüntü Düzenleme",
        "👤 Yüz Algılama",
        "🖼️ Fotoğraf Karşılaştırma",
    ],
    key="navigation"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📂 Fotoğrafını Yükle")

sidebar_upload = st.sidebar.file_uploader(
    "JPG, JPEG veya PNG",
    type=["jpg", "jpeg", "png"],
    key="sidebar_upload"
)

if sidebar_upload is not None:
    new_bytes = sidebar_upload.getvalue()

    if st.session_state.photo_bytes != new_bytes:
        st.session_state.photo_bytes = new_bytes
        st.session_state.photo_name = sidebar_upload.name
        st.session_state.edited_image = None

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div class="panel" style="text-align:center; padding:6px;">
    <div style="font-size:16px;">🤎</div>
    <b style="color:#514943; font-size:11px;">FotoRestore v5.0</b>
    <p style="font-size:9px; color:#8A817B;">
        Görüntü işleme teknolojileriyle
        fotoğraflarınızı yenileyin.
    </p>
</div>
""", unsafe_allow_html=True)


original = load_photo()


if page == "🏠 Ana Sayfa":

    animation_html = """
    <html>
    <head>
    <style>
    body {
        margin:0;
        background:transparent;
    }
    .scene {
        width:100%;
        max-width:360px;
        height:190px;
        margin:auto;
        position:relative;
        overflow:hidden;
        border-radius:9px;
        border:1px solid #E7C8BA;
        box-shadow:0 3px 10px rgba(100,70,55,.08);
    }
    .scene img {
        width:100%;
        height:100%;
        object-fit:contain;
        position:absolute;
        background:#F3F0EC;
        inset:0;
    }
    .old {
        filter:grayscale(1) sepia(.35) blur(2px) brightness(.75);
    }
    .new {
        filter:saturate(1.3) contrast(1.15) brightness(1.05);
        clip-path:inset(0 100% 0 0);
        animation:reveal 6s linear infinite;
    }
    .line {
        position:absolute;
        top:0;
        bottom:0;
        width:2px;
        background:#FFFFFF;
        box-shadow:0 0 8px #D9957D;
        animation:move 6s linear infinite;
    }
    .tag {
        position:absolute;
        bottom:7px;
        padding:4px 8px;
        background:#514943dd;
        color:white;
        border-radius:10px;
        font-family:Arial;
        font-size:9px;
    }
    .left {left:8px;}
    .right {right:8px;}
    @keyframes reveal {
        0% {clip-path:inset(0 100% 0 0);}
        85%,100% {clip-path:inset(0 0 0 0);}
    }
    @keyframes move {
        0% {left:0;}
        85%,100% {left:calc(100% - 2px);}
    }
    </style>
    </head>
    <body>
    <div class="scene">
        <img class="old"
        src="https://commons.wikimedia.org/wiki/Special:FilePath/African_American_woman_1890.jpg">
        <img class="new"
        src="https://commons.wikimedia.org/wiki/Special:FilePath/African_American_woman_1890.jpg">
        <div class="line"></div>
        <div class="tag left">ÖNCESİ</div>
        <div class="tag right">SONRASI</div>
    </div>
    </body>
    </html>
    """

    components.html(
        animation_html,
        height=198,
        scrolling=False
    )

    st.markdown("## ✨ FotoRestore Özellikleri")

    cols = st.columns(4)

    features = [
        ("🪄", "Fotoğraf İyileştirme", "Fotoğraflarınızı yenileyin."),
        ("🎨", "Renk Düzenleme", "Renkleri canlandırın."),
        ("🖼️", "Görüntü Düzenleme", "Fotoğrafınızı dilediğiniz gibi düzenleyin."),
        ("👤", "Yüz Algılama", "Fotoğraflardaki yüzleri bulun.")
    ]

    for col, feature in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <div class="feature-text">{feature[2]}</div>
            </div>
            """, unsafe_allow_html=True)




elif page == "🎨 Fotoğraf Filtreleri":

    st.markdown("# 🎨 Fotoğraf Filtreleri")
    st.markdown("20 farklı renk ve görünüm filtresini fotoğrafınız üzerinde deneyin.")

    if original is None:
        st.info("Filtreleri kullanmak için sol menüden bir fotoğraf yükleyin.")
    else:
        filter_names = [
            "Canlı Renkler", "Siyah Beyaz", "Sepya", "Vintage", "Sıcak Ton",
            "Soğuk Ton", "Sinematik", "Pastel", "Dramatik", "Parlak",
            "Soluk", "Retro", "Mor Rüya", "Doğa", "Okyanus", "Çöl",
            "Gece", "Portre", "Yüksek Kontrast", "Eski Gazete"
        ]
        descriptions = {
            "Canlı Renkler": "Doygunluğu ve canlılığı artırır.",
            "Siyah Beyaz": "Gri tonlama ve hafif film greni uygular.",
            "Sepya": "Klasik eski fotoğraf tonları verir.",
            "Vintage": "Sıcak, soluk ve kenarları hafif kararmış görünüm.",
            "Sıcak Ton": "Kırmızı ve sarı tonları güçlendirir.",
            "Soğuk Ton": "Mavi tonları öne çıkarır.",
            "Sinematik": "Kontrastlı renkler ve sinema şeritleri ekler.",
            "Pastel": "Yumuşak ve açık tonlar oluşturur.",
            "Dramatik": "Kontrastı artırır ve kenarları karartır.",
            "Parlak": "Yumuşak ışık yayılması oluşturur.",
            "Soluk": "Mat ve solgun renk görünümü verir.",
            "Retro": "Film greni ve çizik dokusu ekler.",
            "Mor Rüya": "Mor ve pembe tonları öne çıkarır.",
            "Doğa": "Yeşil tonları güçlendirir.",
            "Okyanus": "Mavi ve turkuaz tonları öne çıkarır.",
            "Çöl": "Sıcak kum ve toprak tonları verir.",
            "Gece": "Soğuk ve neon esintili görünüm oluşturur.",
            "Portre": "Bilateral filtre ile yumuşak görünüm sağlar.",
            "Yüksek Kontrast": "Açık ve koyu alanlar arasındaki farkı artırır.",
            "Eski Gazete": "Siyah-beyaz gazete baskısı görünümü verir."
        }
        selected_filter = st.selectbox("Bir filtre seçin", filter_names, key="gallery_filter")
        st.caption(descriptions[selected_filter])
        preview = apply_filter(original, selected_filter)
        left, right = st.columns(2)
        with left:
            st.image(original, caption="Orijinal Fotoğraf", use_container_width=True)
        with right:
            st.image(preview, caption=selected_filter, use_container_width=True)
        if st.button("🎨 Filtreyi Fotoğrafıma Uygula", use_container_width=True, key="apply_gallery_filter"):
            st.session_state.edited_image = preview.copy()
            st.session_state.active_filter = selected_filter
            st.success(f"{selected_filter} filtresi uygulandı.")
        if st.session_state.edited_image is not None:
            st.markdown("### Son düzenlemeniz")
            st.image(st.session_state.edited_image, use_container_width=True)
            show_download(st.session_state.edited_image, "fotorestore_filtre.png")


elif page == "✨ Özel Efektler":

    st.markdown("# ✨ Özel Efektler")
    st.caption("Fotoğrafınıza zarif çıkartmalar, yazılar ve yaratıcı dokunuşlar ekleyin.")

    if "custom_stickers" not in st.session_state:
        st.session_state.custom_stickers = []
    if "custom_texts" not in st.session_state:
        st.session_state.custom_texts = []

    if original is None:
        st.info("Özel efektleri kullanmak için sol menüden bir fotoğraf yükleyin.")
    else:
        sticker_catalog = {
            "Romantik": ["💗", "💖", "💕", "💘", "🌹", "💐", "🦋", "💌"],
            "Doğa": ["🌸", "🌼", "🌷", "🌿", "🍃", "🌙", "☀️", "⭐"],
            "Minimal": ["✦", "✧", "♡", "☆", "☾", "♛", "❋", "∞"],
            "Seyahat": ["✈️", "🧳", "🌍", "📍", "🌴", "🌊", "☁️", "🚲"],
            "Kutlama": ["🎀", "🎁", "🎉", "🥂", "✨", "💫", "🪩", "🎂"]
        }

        left, right = st.columns([0.88, 1.55], gap="medium")

        with left:
            st.markdown("### Çıkartma koleksiyonu")
            category = st.selectbox(
                "Koleksiyon",
                list(sticker_catalog.keys()),
                key="sticker_category_compact"
            )
            sticker_columns = st.columns(4)
            for index, sticker in enumerate(sticker_catalog[category]):
                with sticker_columns[index % 4]:
                    if st.button(
                        sticker,
                        key=f"sticker_pick_compact_{category}_{index}",
                        use_container_width=True
                    ):
                        st.session_state.selected_sticker = sticker

            selected_sticker = st.session_state.get("selected_sticker", "✨")
            st.markdown(f"**Seçili:** {selected_sticker}")

            with st.expander("Çıkartma ayarları", expanded=True):
                sticker_size = st.slider("Boyut", 22, 150, 58, key="sticker_size_compact")
                sticker_rotation = st.slider("Döndürme", -180, 180, 0, 5, key="sticker_rotation_compact")
                sticker_opacity = st.slider("Saydamlık", 20, 100, 100, key="sticker_opacity_compact")
                sticker_position = st.selectbox(
                    "Hızlı konum",
                    ["Serbest konum", "Sol üst", "Üst orta", "Sağ üst", "Orta sol", "Tam orta", "Orta sağ", "Sol alt", "Alt orta", "Sağ alt"],
                    key="sticker_position_compact"
                )
                st.markdown("**Fotoğraf efekti**")
                custom_effect_name = st.selectbox(
                    "Uygulanacak efekt",
                    ["Efekt yok", "Glow", "Vignette", "Film Grain", "Light Leak", "Glitch", "Chromatic Aberration", "Bloom", "Noise"],
                    key="custom_effect_name_compact"
                )
                custom_effect_strength = st.slider(
                    "Efekt yoğunluğu", 0, 100, 50,
                    key="custom_effect_strength_compact",
                    disabled=custom_effect_name == "Efekt yok"
                )
                if st.button("✨ Efekti Uygula", key="apply_custom_effect_compact", use_container_width=True):
                    if custom_effect_name == "Efekt yok":
                        st.session_state.custom_effect_applied = False
                        st.info("Önce uygulanacak bir efekt seçin.")
                    else:
                        st.session_state.custom_effect_applied = True
                        st.session_state.custom_effect_name = custom_effect_name
                        st.session_state.custom_effect_strength = custom_effect_strength
                        st.success(f"{custom_effect_name} efekti fotoğrafa uygulandı.")
                if sticker_position == "Serbest konum":
                    pos_col1, pos_col2 = st.columns(2)
                    sticker_x = pos_col1.slider("Yatay", 0, 100, 50, key="sticker_x_compact")
                    sticker_y = pos_col2.slider("Dikey", 0, 100, 50, key="sticker_y_compact")
                else:
                    positions = {
                        "Sol üst": (12, 12), "Üst orta": (50, 12), "Sağ üst": (88, 12),
                        "Orta sol": (12, 50), "Tam orta": (50, 50), "Orta sağ": (88, 50),
                        "Sol alt": (12, 88), "Alt orta": (50, 88), "Sağ alt": (88, 88)
                    }
                    sticker_x, sticker_y = positions[sticker_position]

                if st.button("＋ Fotoğrafa ekle", key="add_custom_sticker_compact", use_container_width=True):
                    st.session_state.custom_stickers.append({
                        "symbol": selected_sticker,
                        "size": sticker_size,
                        "x": sticker_x,
                        "y": sticker_y,
                        "rotation": sticker_rotation,
                        "opacity": sticker_opacity
                    })
                    st.rerun()

            with st.expander("Yazı ekle"):
                overlay_text = st.text_input("Metin", placeholder="Güzel anılar...")
                text_color = st.color_picker("Yazı rengi", "#FFFFFF")
                text_size = st.slider("Yazı boyutu", 14, 80, 30, key="overlay_text_size_compact")
                text_x = st.slider("Yatay konum", 0, 100, 50, key="overlay_text_x_compact")
                text_y = st.slider("Dikey konum", 0, 100, 85, key="overlay_text_y_compact")
                if st.button("＋ Yazıyı ekle", key="add_custom_text_compact", use_container_width=True):
                    if overlay_text.strip():
                        st.session_state.custom_texts.append({
                            "text": overlay_text.strip(),
                            "color": text_color,
                            "size": text_size,
                            "x": text_x,
                            "y": text_y
                        })
                        st.rerun()
                    else:
                        st.warning("Önce eklenecek yazıyı girin.")

            with st.expander("Çerçeve ve ışık"):
                frame_style = st.selectbox(
                    "Çerçeve",
                    ["Çerçevesiz", "Beyaz", "Krem", "Terracotta", "İnce siyah"],
                    key="frame_style_compact"
                )
                frame_width = st.slider("Çerçeve kalınlığı", 3, 30, 10, key="frame_width_compact")
                light_style = st.selectbox(
                    "Işık dokunuşu",
                    ["Efekt yok", "Altın saat ışığı", "Yumuşak parıltı", "Lens parlaması", "Işıltılı atmosfer"],
                    key="light_style_compact"
                )
                light_strength = st.slider("Işık yoğunluğu", 0, 100, 30, key="light_strength_compact")

        preview = original.copy()
        height, width = preview.shape[:2]

        if st.session_state.get("custom_effect_applied", False):
            preview = apply_effect(
                preview,
                st.session_state.custom_effect_name,
                st.session_state.custom_effect_strength
            )

        if light_style != "Efekt yok" and light_strength > 0:
            overlay = preview.astype(np.float32)
            yy, xx = np.mgrid[0:height, 0:width]
            amount = light_strength / 100.0
            if light_style == "Yumuşak parıltı":
                blurred = cv2.GaussianBlur(preview, (0, 0), 16)
                overlay = overlay * (1 - 0.28 * amount) + blurred.astype(np.float32) * (0.28 * amount)
            else:
                center_x = int(width * 0.78)
                center_y = int(height * 0.12)
                radius = max(width, height) * (0.38 if light_style == "Lens parlaması" else 0.65)
                glow = np.exp(-((xx - center_x) ** 2 + (yy - center_y) ** 2) / (2 * radius ** 2))
                if light_style == "Lens parlaması":
                    glow += 0.35 * np.exp(-((xx - width * .48) ** 2 + (yy - height * .42) ** 2) / (2 * (radius * .18) ** 2))
                if light_style == "Altın saat ışığı":
                    overlay[:, :, 0] += glow * 18 * amount
                    overlay[:, :, 1] += glow * 30 * amount
                    overlay[:, :, 2] += glow * 62 * amount
                else:
                    overlay[:, :, 0] += glow * 25 * amount
                    overlay[:, :, 1] += glow * 35 * amount
                    overlay[:, :, 2] += glow * 55 * amount
            preview = np.clip(overlay, 0, 255).astype(np.uint8)

        pil_image = Image.fromarray(preview.astype(np.uint8)).convert("RGBA")

        font_candidates = [
            "C:/Windows/Fonts/seguiemj.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
        ]

        def get_overlay_font(size):
            for font_path in font_candidates:
                try:
                    return ImageFont.truetype(font_path, size=size)
                except OSError:
                    continue
            return ImageFont.load_default()

        for item in st.session_state.custom_stickers:
            sticker_layer = Image.new("RGBA", pil_image.size, (0, 0, 0, 0))
            sticker_draw = ImageDraw.Draw(sticker_layer)
            font = get_overlay_font(item["size"])
            px = int(width * item["x"] / 100)
            py = int(height * item["y"] / 100)
            alpha = int(255 * item.get("opacity", 100) / 100)
            sticker_draw.text(
                (px, py),
                item["symbol"],
                font=font,
                fill=(255, 255, 255, alpha),
                stroke_width=max(1, item["size"] // 22),
                stroke_fill=(190, 105, 65, alpha),
                anchor="mm"
            )
            sticker_layer = sticker_layer.rotate(
                item["rotation"],
                resample=Image.Resampling.BICUBIC,
                center=(px, py)
            )
            pil_image = Image.alpha_composite(pil_image, sticker_layer)

        draw = ImageDraw.Draw(pil_image)
        for item in st.session_state.custom_texts:
            font = get_overlay_font(item["size"])
            px = int(width * item["x"] / 100)
            py = int(height * item["y"] / 100)
            rgb = tuple(int(item["color"].lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
            draw.text(
                (px, py),
                item["text"],
                font=font,
                fill=rgb + (255,),
                stroke_width=2,
                stroke_fill=(30, 25, 20, 150),
                anchor="mm"
            )

        preview = np.array(pil_image.convert("RGB"))
        frame_colors = {
            "Beyaz": (255, 255, 255),
            "Krem": (244, 229, 210),
            "Terracotta": (205, 119, 85),
            "İnce siyah": (35, 35, 35)
        }
        if frame_style != "Çerçevesiz":
            preview = cv2.copyMakeBorder(
                preview, frame_width, frame_width, frame_width, frame_width,
                cv2.BORDER_CONSTANT, value=frame_colors[frame_style]
            )

        with right:
            st.markdown("### Fotoğraf ön izlemesi")
            st.image(preview, use_container_width=True)
            st.caption("Her yeni çıkartma kendi konum ayarıyla eklenir; aynı fotoğrafa farklı yerlere birden fazla çıkartma yerleştirebilirsiniz.")

            if st.session_state.custom_stickers or st.session_state.custom_texts:
                st.markdown("**Eklenen öğeler**")
                for index, item in enumerate(st.session_state.custom_stickers):
                    st.caption(f"Çıkartma {index + 1}: {item['symbol']} · X: {item['x']} · Y: {item['y']}")
                for index, item in enumerate(st.session_state.custom_texts):
                    st.caption(f"Yazı {index + 1}: {item['text']}")

            action_col1, action_col2 = st.columns(2)
            with action_col1:
                if st.button("Son öğeyi kaldır", use_container_width=True, key="remove_last_overlay"):
                    if st.session_state.custom_texts:
                        st.session_state.custom_texts.pop()
                    elif st.session_state.custom_stickers:
                        st.session_state.custom_stickers.pop()
                    st.rerun()
            with action_col2:
                if st.button("Tümünü temizle", use_container_width=True, key="clear_all_overlays"):
                    st.session_state.custom_stickers = []
                    st.session_state.custom_texts = []
                    st.rerun()

            if st.button("✓ Tasarımı uygula ve indir", use_container_width=True, key="apply_custom_design_compact"):
                st.session_state.edited_image = preview.copy()
                show_download(preview, "fotorestore_ozel_tasarim.png")

elif page == "✨ Fotoğraf İyileştirme":

    st.markdown("# ✨ Fotoğraf İyileştirme")
    st.markdown(
        "Fotoğrafınızın renklerini, parlaklığını ve kalitesini düzenleyin."
    )

    if original is None:
        st.info("İşleme başlamak için sol menüden bir fotoğraf yükleyin.")

    else:

        st.markdown("### 🖼️ Orijinal Fotoğraf")

        st.image(
            original,
            use_container_width=True
        )

        st.markdown("### 🛠️ İyileştirme Araçları")

        tab1, tab2, tab3 = st.tabs([
            "Temel Ayarlar",
            "Gelişmiş Ayarlar",
            "Filtreler"
        ])

        with tab1:
            col1, col2 = st.columns(2)

            with col1:
                brightness = st.slider(
                    "☀️ Parlaklık",
                    -100, 100, 0
                )

                contrast = st.slider(
                    "◐ Kontrast",
                    0.5, 3.0, 1.0
                )

            with col2:
                saturation = st.slider(
                    "🌈 Renk Canlılığı",
                    0.0, 3.0, 1.0
                )

                sharpness = st.slider(
                    "🔍 Keskinleştirme",
                    0.0, 3.0, 0.0
                )

        with tab2:
            denoise = st.slider(
                "🧹 Gürültü Giderme",
                0, 10, 0
            )

            use_clahe = st.checkbox(
                "CLAHE Kontrast İyileştirme"
            )

            clip_limit = st.slider(
                "CLAHE Etki Seviyesi",
                1.0, 5.0, 2.0,
                disabled=not use_clahe
            )

        with tab3:
            filter_type = st.selectbox(
                "🎨 Fotoğraf Filtresi",
                ["Normal", "Siyah Beyaz", "Sepya", "Vintage"]
            )

            rotation = st.selectbox(
                "🔄 Döndürme",
                ["Döndürme yok", "90 Derece", "180 Derece", "270 Derece"]
            )

            flip = st.selectbox(
                "↔️ Çevirme",
                ["Çevirme yok", "Yatay çevir", "Dikey çevir"]
            )

        if st.button("✨ Fotoğrafı İyileştir", use_container_width=True):

            st.session_state.edited_image = enhance_photo(
                original,
                brightness,
                contrast,
                saturation,
                sharpness,
                denoise,
                use_clahe,
                clip_limit,
                filter_type,
                rotation,
                flip
            )

        if st.session_state.edited_image is not None:

            st.markdown("### 💎 İyileştirilmiş Fotoğraf")

            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    original,
                    caption="Orijinal",
                    use_container_width=True
                )

            with col2:
                st.image(
                    st.session_state.edited_image,
                    caption="İyileştirilmiş",
                    use_container_width=True
                )

            show_download(st.session_state.edited_image)


elif page == "🖼️ Görüntü Düzenleme":

    st.markdown("# 🖼️ Görüntü Düzenleme")
    st.markdown(
        "Çizikleri azaltın, arka planı yumuşatın ve solmuş renkleri canlandırın."
    )

    if original is None:
        st.info("İşleme başlamak için sol menüden bir fotoğraf yükleyin.")

    else:

        operation = st.selectbox(
            "Uygulanacak İşlemi Seçin",
            [
                "Çizik ve Küçük Lekeleri Azaltma",
                "Arka Planı Bulanıklaştırma",
                "Solmuş Renkleri Canlandırma",
                "Gürültü Temizleme",
                "Netlik Artırma",
                "Gri Tonlama",
                "Gaussian Blur",
                "Median Blur",
                "Canny Kenar Tespiti",
                "Yatay Çevirme",
                "Dikey Çevirme",
                "90 Derece Döndürme"
            ]
        )

        col1, col2 = st.columns(2)

        with col1:
            st.image(
                original,
                caption="Orijinal Fotoğraf",
                use_container_width=True
            )

        if operation == "Çizik ve Küçük Lekeleri Azaltma":
            st.caption("İnce çatlakları, açık renkli çizikleri ve küçük lekeleri çok ölçekli olarak tespit edip yalnızca seçilen hasarlı pikselleri onarır. Ağır hasarlı bölgelerde sonuç yaklaşık olabilir.")
            st.markdown("**Çizik temizleme gücü**")
            repair_level = st.segmented_control(
                "Çizik temizleme gücü",
                options=["Hafif", "Dengeli", "Güçlü"],
                default="Güçlü",
                selection_mode="single",
                label_visibility="collapsed",
                key="scratch_repair_level"
            )
            if repair_level is None:
                repair_level = "Güçlü"
            level_settings = {
                "Hafif": {"threshold": 34, "min_area": 4, "max_fraction": 0.0025, "min_aspect": 1.8, "radius": 2, "method": cv2.INPAINT_TELEA},
                "Dengeli": {"threshold": 27, "min_area": 4, "max_fraction": 0.0050, "min_aspect": 1.5, "radius": 3, "method": cv2.INPAINT_TELEA},
                "Güçlü": {"threshold": 23, "min_area": 5, "max_fraction": 0.0080, "min_aspect": 1.35, "radius": 3, "method": cv2.INPAINT_NS}
            }
            settings = level_settings[repair_level]

            gray_for_mask = cv2.cvtColor(original, cv2.COLOR_RGB2GRAY)
            gray_for_mask = cv2.GaussianBlur(gray_for_mask, (3, 3), 0)
            damage_response = np.zeros_like(gray_for_mask)

            for length in (9, 15, 23, 31):
                for kernel_size in ((length, 3), (3, length), (length, 5), (5, length)):
                    line_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
                    bright_lines = cv2.morphologyEx(gray_for_mask, cv2.MORPH_TOPHAT, line_kernel)
                    dark_lines = cv2.morphologyEx(gray_for_mask, cv2.MORPH_BLACKHAT, line_kernel)
                    damage_response = cv2.max(damage_response, cv2.max(bright_lines, dark_lines))

            _, candidate_mask = cv2.threshold(
                damage_response,
                settings["threshold"],
                255,
                cv2.THRESH_BINARY
            )

            candidate_mask = cv2.morphologyEx(
                candidate_mask,
                cv2.MORPH_OPEN,
                np.ones((2, 2), np.uint8)
            )

            count, labels, stats, centers = cv2.connectedComponentsWithStats(
                candidate_mask,
                connectivity=8
            )
            mask = np.zeros_like(candidate_mask)
            image_area = original.shape[0] * original.shape[1]
            max_component_area = max(30, int(image_area * settings["max_fraction"]))

            for component_id in range(1, count):
                x, y, component_width, component_height, area = stats[component_id]
                longer_side = max(component_width, component_height)
                shorter_side = max(1, min(component_width, component_height))
                aspect_ratio = longer_side / shorter_side
                compactness = area / max(1, component_width * component_height)
                is_thin_damage = aspect_ratio >= settings["min_aspect"] and compactness <= 0.72
                is_small_spot = area <= 18 and longer_side <= 7
                if settings["min_area"] <= area <= max_component_area and (is_thin_damage or is_small_spot):
                    mask[labels == component_id] = 255

            if repair_level == "Güçlü":
                mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))

            if np.any(mask):
                result = cv2.inpaint(
                    original,
                    mask,
                    settings["radius"],
                    settings["method"]
                )
                blend_strength = {"Hafif": 0.78, "Dengeli": 0.88, "Güçlü": 0.94}[repair_level]
                result = cv2.addWeighted(original, 1 - blend_strength, result, blend_strength, 0)
            else:
                result = original.copy()

            if not np.any(mask):
                st.warning("Bu fotoğrafta seçilen hassasiyette çizik tespit edilemedi. Daha yüksek çözünürlüklü bir fotoğraf deneyebilirsiniz.")
            else:
                st.caption(f"Tespit edilen ve onarıma alınan alan: %{(np.count_nonzero(mask) / mask.size) * 100:.1f}")

        elif operation == "Arka Planı Bulanıklaştırma":
            st.caption("Merkezdeki konuyu yaklaşık olarak koruyan basit bir maske kullanır; karmaşık sahnelerde kenarlar tam doğru ayrılmayabilir.")
            strength = st.slider("Bulanıklık seviyesi", 5, 41, 21, step=2)
            h, w = original.shape[:2]
            blurred_bg = cv2.GaussianBlur(original, (strength, strength), 0)
            mask = np.zeros((h, w), dtype=np.uint8)
            cv2.ellipse(mask, (w // 2, h // 2), (int(w * 0.30), int(h * 0.42)), 0, 0, 360, 255, -1)
            mask = cv2.GaussianBlur(mask, (31, 31), 0)
            alpha = (mask.astype(np.float32) / 255.0)[:, :, None]
            result = (original.astype(np.float32) * alpha + blurred_bg.astype(np.float32) * (1 - alpha)).clip(0, 255).astype(np.uint8)

        elif operation == "Solmuş Renkleri Canlandırma":
            st.caption("LAB renk uzayında yerel kontrastı artırarak solgun görünümü azaltır.")
            lab = cv2.cvtColor(original, cv2.COLOR_RGB2LAB)
            l, a, b = cv2.split(lab)
            clip = st.slider("Canlandırma gücü", 1.0, 4.0, 2.0, step=0.5)
            clahe = cv2.createCLAHE(clipLimit=float(clip), tileGridSize=(8, 8))
            l = clahe.apply(l)
            result = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2RGB)

        elif operation == "Gürültü Temizleme":
            strength = st.slider("Temizleme gücü", 3, 15, 7, step=2)
            result = cv2.fastNlMeansDenoisingColored(original, None, strength, strength, 7, 21)

        elif operation == "Netlik Artırma":
            amount = st.slider("Netlik gücü", 0.5, 2.5, 1.2, step=0.1)
            soft = cv2.GaussianBlur(original, (0, 0), 2)
            result = cv2.addWeighted(original, 1 + amount, soft, -amount, 0)

        elif operation == "Gri Tonlama":
            result = cv2.cvtColor(
                original,
                cv2.COLOR_RGB2GRAY
            )
            result = cv2.cvtColor(
                result,
                cv2.COLOR_GRAY2RGB
            )

        elif operation == "Gaussian Blur":
            kernel = st.slider(
                "Bulanıklık Seviyesi",
                3, 21, 7, step=2
            )

            result = cv2.GaussianBlur(
                original,
                (kernel, kernel),
                0
            )

        elif operation == "Median Blur":
            kernel = st.slider(
                "Filtre Boyutu",
                3, 21, 5, step=2
            )

            result = cv2.medianBlur(
                original,
                kernel
            )

        elif operation == "Canny Kenar Tespiti":
            threshold1 = st.slider(
                "Alt Eşik",
                0, 255, 100
            )

            threshold2 = st.slider(
                "Üst Eşik",
                0, 255, 200
            )

            gray = cv2.cvtColor(
                original,
                cv2.COLOR_RGB2GRAY
            )

            edges = cv2.Canny(
                gray,
                threshold1,
                threshold2
            )

            result = cv2.cvtColor(
                edges,
                cv2.COLOR_GRAY2RGB
            )

        elif operation == "Unsharp Mask":
            amount = st.slider(
                "Keskinleştirme Gücü",
                0.5, 3.0, 1.5
            )

            blurred = cv2.GaussianBlur(
                original,
                (0, 0),
                3
            )

            result = cv2.addWeighted(
                original,
                1 + amount,
                blurred,
                -amount,
                0
            )

        elif operation == "Yatay Çevirme":
            result = cv2.flip(original, 1)

        elif operation == "Dikey Çevirme":
            result = cv2.flip(original, 0)

        elif operation == "90 Derece Döndürme":
            result = cv2.rotate(
                original,
                cv2.ROTATE_90_CLOCKWISE
            )

        with col2:
            st.image(
                result,
                caption=operation,
                use_container_width=True
            )

        st.session_state.edited_image = result

        show_download(result)


elif page == "👤 Yüz Algılama":

    st.markdown("# 👤 Yüz Algılama")
    st.markdown(
        "OpenCV kullanarak fotoğraflardaki yüzleri otomatik olarak tespit edin."
    )

    if original is None:
        st.info("İşleme başlamak için sol menüden bir fotoğraf yükleyin.")

    else:

        st.image(
            original,
            caption="Yüklenen Fotoğraf",
            use_container_width=True
        )

        if st.button("🔍 Yüzleri Algıla", use_container_width=True):

            gray = cv2.cvtColor(
                original,
                cv2.COLOR_RGB2GRAY
            )

            cascade_path = (
                cv2.data.haarcascades +
                "haarcascade_frontalface_default.xml"
            )

            face_cascade = cv2.CascadeClassifier(
                cascade_path
            )

            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            result = original.copy()

            for (x, y, w, h) in faces:
                cv2.rectangle(
                    result,
                    (x, y),
                    (x + w, y + h),
                    (60, 230, 130),
                    3
                )

            st.session_state.face_result = result
            st.session_state.face_count = len(faces)

        if "face_result" in st.session_state:

            st.image(
                st.session_state.face_result,
                caption="Yüz Algılama Sonucu",
                use_container_width=True
            )

            st.success(
                f"Algılanan yüz sayısı: {st.session_state.face_count}"
            )

            show_download(
                st.session_state.face_result,
                "fotorestore_yuz_algilama.png"
            )


elif page == "🖼️ Fotoğraf Karşılaştırma":

    st.markdown("# 🖼️ Fotoğraf Karşılaştırma")
    st.markdown(
        "Orijinal fotoğrafınız ile düzenlenmiş fotoğrafınızı karşılaştırın."
    )

    if original is None:
        st.info("İşleme başlamak için sol menüden bir fotoğraf yükleyin.")

    else:

        if st.session_state.edited_image is None:
            st.warning(
                "Henüz düzenlenmiş bir fotoğrafınız yok. "
                "Önce Fotoğraf İyileştirme veya Görüntü İşleme sayfasını kullanın."
            )

            st.image(
                original,
                caption="Orijinal Fotoğraf",
                use_container_width=True
            )

        else:

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### 📷 Öncesi")

                st.image(
                    original,
                    use_container_width=True
                )

            with col2:
                st.markdown("### ✨ Sonrası")

                st.image(
                    st.session_state.edited_image,
                    use_container_width=True
                )

            st.success(
                "Fotoğraflarınız başarıyla karşılaştırılıyor."
            )

            show_download(st.session_state.edited_image)


st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#A69A93; padding:5px; font-size:10px;">
    📸 <b>FotoRestore</b>
    <br>
    Fotoğraflarınıza yeniden hayat verin.
</div>
""", unsafe_allow_html=True)