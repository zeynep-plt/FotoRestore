import streamlit as st
import streamlit.components.v1 as components
import cv2
import numpy as np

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
    background: #FAF8F5;
    height: 2rem;
}

[data-testid="stToolbar"] {
    background: transparent;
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
    padding: 4px;
    font-size: 10px;
}

div[data-testid="stFileUploader"] button {
    font-size: 10px !important;
    padding: 3px 7px !important;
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
        "⚙️ Görüntü İşleme",
        "👤 Yüz Algılama",
        "🖼️ Fotoğraf Karşılaştırma",
        "ℹ️ Hakkında"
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

    st.markdown("""
    <div class="hero-title">FotoRestore</div>
    <div class="hero-subtitle">
        Fotoğraflarınıza Yeniden Hayat Verin
    </div>
    <div class="hero-description">
        Eski, bulanık ve soluk fotoğraflarınızı
        gelişmiş görüntü işleme teknikleriyle yenileyin.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel" style="text-align:center; max-width:560px; margin:0 auto 5px auto;">
        <div style="font-size:19px;">📸</div>
        <h2 style="font-size:14px !important; margin:2px 0; color:#514943;">
            Geçmişi Yeniden Canlandırın
        </h2>
        <p style="font-size:9px !important; margin:0; color:#817873;">
            Fotoğraflarınızı yükleyin, görüntü işleme araçlarını
            keşfedin ve sonuçları kaydedin.
        </p>
    </div>
    """, unsafe_allow_html=True)

    animation_html = """
    <html>
    <head>
    <style>
    body {
        margin:0;
        background:transparent;
    }
    .scene {
        max-width:390px;
        height:140px;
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
        object-fit:cover;
        position:absolute;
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
        src="https://commons.wikimedia.org/wiki/Special:FilePath/Woman_1900_hg.jpg">
        <img class="new"
        src="https://commons.wikimedia.org/wiki/Special:FilePath/Woman_1900_hg.jpg">
        <div class="line"></div>
        <div class="tag left">ÖNCESİ</div>
        <div class="tag right">SONRASI</div>
    </div>
    </body>
    </html>
    """

    components.html(
        animation_html,
        height=150,
        scrolling=False
    )

    st.markdown("## ✨ FotoRestore Özellikleri")

    cols = st.columns(4)

    features = [
        ("🪄", "Fotoğraf İyileştirme", "Fotoğraflarınızı yenileyin."),
        ("🎨", "Renk Düzenleme", "Renkleri canlandırın."),
        ("⚙️", "Görüntü İşleme", "Farklı algoritmaları deneyin."),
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

    st.markdown("### 📂 Fotoğrafını Yükle")

    home_upload = st.file_uploader(
        "Fotoğraf seç",
        type=["jpg", "jpeg", "png"],
        key="home_upload"
    )

    if home_upload is not None:
        new_bytes = home_upload.getvalue()

        if st.session_state.photo_bytes != new_bytes:
            st.session_state.photo_bytes = new_bytes
            st.session_state.photo_name = home_upload.name
            st.session_state.edited_image = None

        st.success("Fotoğraf başarıyla yüklendi.")

        st.image(
            load_photo(),
            caption="Yüklenen Fotoğraf",
            use_container_width=True
        )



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
    st.markdown("Fotoğrafınıza ışık, doku ve dijital efektler ekleyin.")

    if original is None:
        st.info("Efektleri kullanmak için sol menüden bir fotoğraf yükleyin.")
    else:
        effect_names = ["Glow", "Vignette", "Film Grain", "Light Leak", "Glitch", "Chromatic Aberration", "Bloom", "Noise"]
        effect_descriptions = {
            "Glow": "Fotoğrafa yumuşak bir ışıltı ekler.",
            "Vignette": "Fotoğrafın kenarlarını karartır.",
            "Film Grain": "Analog film tanecikleri ekler.",
            "Light Leak": "Bir köşeden sıcak ışık sızıntısı oluşturur.",
            "Glitch": "Renk kanallarında dijital kayma oluşturur.",
            "Chromatic Aberration": "Kırmızı ve mavi kanalları hafifçe kaydırır.",
            "Bloom": "Parlak alanların çevresinde ışık yayılması oluşturur.",
            "Noise": "Fotoğrafa ayarlanabilir rastgele gürültü ekler."
        }
        selected_effect = st.selectbox("Bir efekt seçin", effect_names, key="gallery_effect")
        strength = st.slider("Efekt yoğunluğu", 0, 100, 55, key="effect_strength")
        st.caption(effect_descriptions[selected_effect])
        preview = apply_effect(original, selected_effect, strength)
        left, right = st.columns(2)
        with left:
            st.image(original, caption="Orijinal Fotoğraf", use_container_width=True)
        with right:
            st.image(preview, caption=f"{selected_effect} – %{strength}", use_container_width=True)
        if st.button("✨ Efekti Fotoğrafıma Uygula", use_container_width=True, key="apply_gallery_effect"):
            st.session_state.edited_image = preview.copy()
            st.session_state.active_effect = selected_effect
            st.success(f"{selected_effect} efekti uygulandı.")
        if st.session_state.edited_image is not None:
            st.markdown("### Son düzenlemeniz")
            st.image(st.session_state.edited_image, use_container_width=True)
            show_download(st.session_state.edited_image, "fotorestore_efekt.png")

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


elif page == "⚙️ Görüntü İşleme":

    st.markdown("# ⚙️ Görüntü İşleme")
    st.markdown(
        "Farklı görüntü işleme algoritmalarını fotoğrafınız üzerinde deneyin."
    )

    if original is None:
        st.info("İşleme başlamak için sol menüden bir fotoğraf yükleyin.")

    else:

        operation = st.selectbox(
            "Uygulanacak İşlemi Seçin",
            [
                "Gri Tonlama",
                "Gaussian Blur",
                "Median Blur",
                "Canny Kenar Tespiti",
                "Unsharp Mask",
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

        if operation == "Gri Tonlama":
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


elif page == "ℹ️ Hakkında":

    st.markdown("# ℹ️ FotoRestore Hakkında")

    st.markdown("""
    <div class="panel">
        <h2>📸 FotoRestore Nedir?</h2>
        <p>
            FotoRestore, eski, bulanık ve düşük kaliteli fotoğrafları
            görüntü işleme teknikleriyle iyileştirmek amacıyla
            geliştirilmiş bir Python uygulamasıdır.
        </p>
        <p>
            Kullanıcılar farklı görüntü işleme algoritmalarını
            deneyebilir, fotoğraflarını düzenleyebilir ve sonuçları
            bilgisayarlarına indirebilir.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 🧰 Kullanılan Teknolojiler")

    cols = st.columns(3)

    technologies = [
        ("🐍", "Python", "Programlama dili"),
        ("👁️", "OpenCV", "Görüntü işleme"),
        ("🌐", "Streamlit", "Kullanıcı arayüzü")
    ]

    for col, tech in zip(cols, technologies):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{tech[0]}</div>
                <div class="feature-title">{tech[1]}</div>
                <div class="feature-text">{tech[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("## ✨ Projenin Özellikleri")

    st.markdown("""
    - Fotoğraf iyileştirme
    - Renk ve parlaklık düzenleme
    - Kontrast iyileştirme
    - CLAHE algoritması
    - Gürültü azaltma
    - Keskinleştirme
    - Gri tonlama
    - Kenar tespiti
    - Yüz algılama
    - Fotoğraf karşılaştırma
    """)

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#A69A93; padding:5px; font-size:10px;">
    📸 <b>FotoRestore</b>
    <br>
    Fotoğraflarınıza yeniden hayat verin.
</div>
""", unsafe_allow_html=True)