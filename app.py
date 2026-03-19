import streamlit as st
import google.generativeai as genai
from PIL import Image
import time

# CAN: I LOVE CODING. 跨境电商 AI 生产线 (超稳渲染旗舰版)
st.set_page_config(page_title="全球 AI 电商生产线", layout="wide", initial_sidebar_state="expanded")

# ==========================================
# 🔑 安全配置
# ==========================================
if "GEMINI_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])
else:
    genai.configure(api_key="AIzaSyD-7CgFMBB2KfeVDaAGVJioI_7SOUczPYE")

# --- UI 样式：黑金生产力 ---
st.markdown("""
    <style>
    /* 侧边栏整体美化 */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #121212 0%, #1e1e1e 100%);
        border-right: 1px solid #333;
    }
    .stSelectbox label, .stFileUploader label { color: #00f2ea !important; font-weight: bold; }
    
    /* 渐变按钮 */
    .stButton>button {
        background: linear-gradient(90deg, #FE2C55 0%, #25F4EE 100%);
        color: white !important;
        border: none;
        padding: 0.75rem;
        font-size: 1.1rem !important;
        font-weight: 800 !important;
        border-radius: 12px;
        transition: 0.3s;
    }
    .stButton>button:hover { opacity: 0.9; transform: scale(1.02); }
    
    /* 文案卡片 */
    .copy-box {
        background: #ffffff;
        padding: 24px;
        border-radius: 16px;
        border: 1px solid #eaeaea;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
    }
    .zh-translate {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #FE2C55;
        font-size: 0.95rem;
        margin-top: 10px;
    }
    
    /* 隐藏页脚 */
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- 侧边栏 ---
with st.sidebar:
    st.markdown("# 🛠️ 生产中心")
    st.markdown("---")
    target_country = st.selectbox("🎯 目标市场", ["🇻🇳 越南 (Vietnam)", "🇺🇸 美国 (USA)", "🇹🇭 泰国 (Thailand)"])
    image_style = st.selectbox("🖼️ 场景画风", ["现代专业影棚", "自然户外实拍", "赛博朋克霓虹", "法式优雅简约"])
    st.markdown("---")
    uploaded_file = st.file_uploader("📤 上传产品图片", type=["jpg", "png", "jpeg", "jfif"])
    st.markdown("---")
    generate_btn = st.button("🚀 开启全球化生产")

# --- 主界面 ---
st.title("🌍 全球 AI 电商生产线")
st.markdown("`Powered by Gemini 3 Flash & Nano Banana 2` — **专业级跨境素材一键生成器**")

if uploaded_file:
    input_img = Image.open(uploaded_file)
    
    col_left, col_right = st.columns([1, 1.4], gap="large")
    
    with col_left:
        st.markdown("### 🖼️ 原始素材")
        st.image(input_img, use_container_width=True)

    if generate_btn:
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # --- 1. 文案：调用 Gemini 3 Flash ---
        status_text.markdown("✍️ **正在分析产品并撰写当地爆款文案...**")
        t_model = genai.GenerativeModel('gemini-3-flash-preview')
        
        t_prompt = f"""
        Role: Senior TikTok/Shopee Specialist.
        Identify product and write marketing copy for {target_country}.
        Requirements:
        1. 【LOCAL】 section: PURE local language (NO Chinese). Use emojis. Focus on selling points.
        2. 【ZH】 section: Accurate Chinese translation.
        Keep it concise and viral.
        """
        
        try:
            res = t_model.generate_content([t_prompt, input_img])
            content = res.text
            with col_right:
                st.markdown('<div class="copy-box">', unsafe_allow_html=True)
                if "【ZH】" in content:
                    parts = content.split("【ZH】")
                    local_txt = parts[0].replace("【LOCAL】", "").strip()
                    zh_txt = parts[1].strip()
                    
                    st.markdown("### 📜 地道推广文案")
                    st.code(local_txt, language="text")
                    
                    st.markdown("### 🇨🇳 中文译文参考")
                    st.markdown(f'<div class="zh-translate">{zh_txt}</div>', unsafe_allow_html=True)
                else:
                    st.write(content)
                st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"文案生成失败: {e}")

        # --- 2. 绘图：调用 Nano Banana 2 (Gemini 3.1 Flash Image) ---
        st.markdown("---")
        st.markdown("### 🎨 AI 营销场景图 (9宫格旗舰渲染)")
        
        scenes = ["极简主图", "细节特写", "亮灯展示", "使用场景", "产品拆解", "精美包装", "材质特写", "质感侧切", "礼赠场景"]
        img_cols = st.columns(3)
        i_model = genai.GenerativeModel('gemini-3.1-flash-image-preview')
        
        for i in range(9):
            # 更新进度
            current_progress = 10 + (i * 10)
            progress_bar.progress(current_progress)
            status_text.markdown(f"🎨 **正在渲染第 {i+1}/9 张场景图: {scenes[i]}...**")
            
            with img_cols[i % 3]:
                try:
                    # 优化 Prompt 减少连接超时的可能性
                    i_prompt = f"Studio product shot, {scenes[i]}, style: {image_style}, high quality, commercial grade."
                    i_res = i_model.generate_content([i_prompt, input_img])
                    
                    if hasattr(i_res, 'images') and len(i_res.images) > 0:
                        st.image(i_res.images[0], use_container_width=True)
                        st.caption(f"✅ {scenes[i]}")
                    else:
                        st.warning("⚠️ 请求成功但未返回图片")
                except Exception:
                    # 如果超时，显示更友好的重试提示
                    st.error(f"❌ {scenes[i]} 连接超时")
                    
        progress_bar.progress(100)
        status_text.success("🎉 生产任务已全部尝试完成！")
        st.balloons()