import gradio as gr
import base64
import os
from app.Story_Generator import generate_content

def get_hero_image_base64():
    """Load the hero background image and return as base64 data URI."""
    img_path = os.path.join(os.path.dirname(__file__), "hero_bg.png")
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")
        return f"data:image/png;base64,{data}"
    return ""

# CSS stored at module level for Gradio 6.0 launch() compatibility
APP_CSS = """

        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,400;1,700&family=Inter:wght@200;300;400;500;600&family=Outfit:wght@200;300;400;500;600&display=swap');

        :root {
            --bg-primary: #060608;
            --bg-secondary: #0c0c10;
            --bg-card: rgba(12, 12, 18, 0.75);
            --bg-card-hover: rgba(18, 18, 28, 0.85);
            --text-primary: #f0ece4;
            --text-secondary: #9a8e78;
            --text-muted: #555248;
            --accent: #d4a853;
            --accent-warm: #e8b94a;
            --accent-glow: rgba(212, 168, 83, 0.2);
            --accent-deep: #c17a2a;
            --border-color: rgba(212, 168, 83, 0.15);
            --border-subtle: rgba(255, 255, 255, 0.06);
            --storm-purple: #2a1b3d;
            --storm-amber: #c8903a;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }

        body, .gradio-container {
            background: var(--bg-primary) !important;
            margin: 0 !important;
            padding: 0 !important;
            font-family: 'Inter', sans-serif !important;
            color: var(--text-primary) !important;
            overflow-x: hidden !important;
        }

        .gradio-container {
            max-width: 100% !important;
            width: 100% !important;
        }

        /* Remove Gradio app top padding */
        div.app, .app { padding-top: 0 !important; }

        /* Hide default Gradio footer */
        footer { display: none !important; }
        .gr-footer { display: none !important; }

        /* ═══════════════════════════════════════════
           3D PARALLAX HERO — Cinematic depth layers
           ═══════════════════════════════════════════ */
        .hero-section {
            position: relative;
            width: 100vw;
            min-height: 100vh;
            margin-left: calc(-50vw + 50%);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            justify-content: center;
            background: #060608;
        }

        /* Base hero background image */
        .hero-bg {
            position: absolute;
            top: 0; left: 0;
            width: 100%;
            height: 100%;
            background-size: cover;
            background-position: center 35%;
            z-index: 1;
            filter: saturate(1.3) contrast(1.1);
        }

        /* Multi-layer gradient overlays for 3D depth */
        .hero-bg::after {
            content: '';
            position: absolute;
            top: 0; left: 0;
            width: 100%; height: 100%;
            background:
                linear-gradient(180deg,
                    rgba(6,6,8, 0.3) 0%,
                    rgba(6,6,8, 0.05) 25%,
                    rgba(6,6,8, 0.15) 50%,
                    rgba(6,6,8, 0.75) 80%,
                    rgba(6,6,8, 0.98) 100%
                ),
                radial-gradient(ellipse at 20% 50%,
                    rgba(42, 27, 61, 0.4) 0%, transparent 60%
                ),
                radial-gradient(ellipse at 80% 30%,
                    rgba(200, 144, 58, 0.15) 0%, transparent 50%
                );
            z-index: 2;
        }

        /* Floating ambient particles */
        .hero-particles {
            position: absolute;
            top: 0; left: 0;
            width: 100%; height: 100%;
            z-index: 3;
            pointer-events: none;
            overflow: hidden;
        }

        .particle {
            position: absolute;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(212,168,83,0.8), transparent);
            animation: particleFloat linear infinite;
            pointer-events: none;
        }

        .particle:nth-child(1) { width: 4px; height: 4px; left: 15%; top: 20%; animation-duration: 8s; animation-delay: 0s; opacity: 0.6; }
        .particle:nth-child(2) { width: 3px; height: 3px; left: 45%; top: 60%; animation-duration: 12s; animation-delay: 2s; opacity: 0.4; }
        .particle:nth-child(3) { width: 5px; height: 5px; left: 75%; top: 35%; animation-duration: 10s; animation-delay: 4s; opacity: 0.5; }
        .particle:nth-child(4) { width: 2px; height: 2px; left: 30%; top: 80%; animation-duration: 9s; animation-delay: 1s; opacity: 0.7; }
        .particle:nth-child(5) { width: 3px; height: 3px; left: 85%; top: 15%; animation-duration: 11s; animation-delay: 3s; opacity: 0.3; }
        .particle:nth-child(6) { width: 6px; height: 6px; left: 55%; top: 45%; animation-duration: 14s; animation-delay: 5s; opacity: 0.35; }

        @keyframes particleFloat {
            0% { transform: translateY(0) translateX(0) scale(1); opacity: 0; }
            15% { opacity: 1; }
            85% { opacity: 1; }
            100% { transform: translateY(-120px) translateX(40px) scale(0.3); opacity: 0; }
        }

        /* Volumetric light rays */
        .hero-rays {
            position: absolute;
            top: 0; right: 0;
            width: 60%; height: 100%;
            z-index: 2;
            background: conic-gradient(from 200deg at 80% 20%,
                transparent 0deg,
                rgba(212,168,83,0.04) 15deg,
                transparent 30deg,
                rgba(212,168,83,0.06) 50deg,
                transparent 65deg,
                rgba(212,168,83,0.03) 80deg,
                transparent 100deg
            );
            animation: rayPulse 8s ease-in-out infinite alternate;
            pointer-events: none;
        }

        @keyframes rayPulse {
            0% { opacity: 0.5; transform: rotate(0deg); }
            100% { opacity: 0.9; transform: rotate(2deg); }
        }

        /* ── Navigation ── */
        .hero-nav {
            position: absolute;
            top: 0; left: 0; right: 0;
            z-index: 20;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1.8rem 3.5rem;
            background: linear-gradient(180deg, rgba(6,6,8,0.5) 0%, transparent 100%);
        }

        .hero-nav-brand {
            font-family: 'Playfair Display', serif;
            font-size: 1.3rem;
            font-weight: 600;
            color: var(--accent);
            letter-spacing: 0.08em;
            text-decoration: none;
        }

        .hero-nav-links {
            display: flex;
            gap: 2.8rem;
        }

        .hero-nav-links a {
            font-family: 'Outfit', sans-serif;
            font-size: 0.8rem;
            font-weight: 300;
            color: rgba(240, 236, 228, 0.65);
            text-decoration: none;
            letter-spacing: 0.5px;
            transition: color 0.3s ease, text-shadow 0.3s ease;
            position: relative;
        }

        .hero-nav-links a::after {
            content: '';
            position: absolute;
            bottom: -4px; left: 0;
            width: 0; height: 1px;
            background: var(--accent);
            transition: width 0.3s ease;
        }

        .hero-nav-links a:hover { color: var(--text-primary); }
        .hero-nav-links a:hover::after { width: 100%; }

        .nav-cta {
            font-family: 'Outfit', sans-serif;
            font-size: 0.78rem;
            font-weight: 400;
            color: var(--bg-primary);
            background: var(--accent);
            padding: 0.55rem 1.6rem;
            border-radius: 50px;
            text-decoration: none;
            letter-spacing: 0.5px;
            transition: all 0.35s ease;
            box-shadow: 0 4px 20px rgba(212,168,83,0.3);
        }

        .nav-cta:hover {
            background: var(--accent-warm);
            transform: scale(1.05);
            box-shadow: 0 6px 30px rgba(212,168,83,0.45);
        }

        /* ── Left-aligned Hero Content (VISITE style) ── */
        .hero-content-left {
            position: relative;
            z-index: 10;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            width: 100%;
            padding: 0 2rem 5rem;
            text-align: center;
            margin-top: -8vh;
        }

        .hero-title-wrapper {
            display: flex;
            align-items: center;
            justify-content: center;
            height: clamp(8rem, 26vw, 30rem);
            margin-bottom: 1.5rem;
        }

        .hero-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 0.6rem;
            font-family: 'Outfit', sans-serif;
            font-size: 0.75rem;
            font-weight: 300;
            color: var(--accent);
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 1.5rem;
            opacity: 0.85;
        }

        .hero-eyebrow-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px; height: 28px;
            border: 1px solid rgba(212,168,83,0.35);
            border-radius: 6px;
            font-size: 0.7rem;
        }

        .hero-title {
            font-family: 'Playfair Display', serif;
            font-size: clamp(6rem, 18vw, 22rem);
            font-weight: 400;
            color: #C1121F;
            line-height: 1;
            letter-spacing: -0.05em;
            text-transform: uppercase;
            margin: 0;
            text-shadow:
                0 0 100px rgba(193, 18, 31, 0.25),
                0 4px 40px rgba(0,0,0,0.5);
            transform: scaleY(1.6) scaleX(0.85);
            transform-origin: center center;
        }

        .hero-description {
            margin-top: 0;
            max-width: 550px;
        }

        .hero-description p {
            font-family: 'Playfair Display', serif;
            font-style: italic;
            font-size: 1.15rem;
            font-weight: 400;
            color: rgba(240, 236, 228, 0.8);
            line-height: 1.7;
            letter-spacing: 0.4px;
        }

        .hero-cta-row {
            display: flex;
            align-items: center;
            gap: 2rem;
            margin-top: 2.5rem;
        }

        .hero-cta-btn {
            display: inline-flex;
            align-items: center;
            gap: 0.8rem;
            font-family: 'Outfit', sans-serif;
            font-size: 0.82rem;
            font-weight: 400;
            color: var(--bg-primary);
            background: var(--accent);
            padding: 0.9rem 2rem;
            border-radius: 50px;
            text-decoration: none;
            letter-spacing: 1px;
            text-transform: uppercase;
            transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
            cursor: pointer;
            box-shadow: 0 6px 30px rgba(212,168,83,0.3);
        }

        .hero-cta-btn:hover {
            background: var(--accent-warm);
            transform: translateY(-2px);
            box-shadow: 0 10px 40px rgba(212,168,83,0.45);
        }

        .hero-cta-btn .arrow {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 26px; height: 26px;
            border-radius: 50%;
            background: rgba(0,0,0,0.15);
            font-size: 0.8rem;
            transition: transform 0.3s ease;
        }

        .hero-cta-btn:hover .arrow { transform: translateX(3px); }

        /* Mouse Scroll Icon */
        .scroll-icon-container {
            position: absolute;
            bottom: 3rem;
            left: 50%;
            transform: translateX(-50%);
            z-index: 20;
            display: flex;
            justify-content: center;
        }

        .mouse-icon {
            width: 28px;
            height: auto;
        }

        .mouse-icon .wheel {
            animation: scrollWheel 2s infinite ease-in-out;
        }

        .mouse-icon .arrow-1 {
            animation: scrollArrow 2s infinite ease-in-out;
            animation-delay: 0.1s;
        }

        .mouse-icon .arrow-2 {
            animation: scrollArrow 2s infinite ease-in-out;
            animation-delay: 0.3s;
        }

        @keyframes scrollWheel {
            0% { transform: translateY(0); opacity: 0.7; }
            50% { transform: translateY(5px); opacity: 0; }
            100% { transform: translateY(0); opacity: 0; }
        }

        @keyframes scrollArrow {
            0% { opacity: 0.2; transform: translateY(-3px); }
            50% { opacity: 0.9; transform: translateY(3px); }
            100% { opacity: 0.2; transform: translateY(-3px); }
        }



        /* ═══════════════════════════════════════════
           MAIN CONTENT — Below hero with depth
           ═══════════════════════════════════════════ */
        #main-content {
            background: linear-gradient(180deg,
                var(--bg-primary) 0%,
                rgba(12, 10, 18, 0.98) 50%,
                var(--bg-primary) 100%
            );
            padding: 0 !important;
            position: relative;
        }

        /* ── Dynamic cinematic background for main content ── */
        #main-content {
            position: relative;
            z-index: 2;
        }
        
        #main-content::before {
            content: '';
            position: absolute;
            top: 0; left: 0;
            width: 100%; height: 100%;
            background: 
                radial-gradient(circle at 15% 30%, rgba(193, 18, 31, 0.08) 0%, transparent 40%),
                radial-gradient(circle at 85% 70%, rgba(212,168,83,0.06) 0%, transparent 50%);
            pointer-events: none;
            z-index: 0;
        }

        /* Ambient floating objects in main content */
        .ambient-objects {
            position: absolute;
            top: 0; left: 0;
            width: 100%; height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }

        .ambient-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(60px);
            opacity: 0.5;
            animation: floatOrb 15s infinite ease-in-out alternate;
        }

        .orb-1 {
            top: 20%; left: -5%;
            width: 400px; height: 400px;
            background: radial-gradient(circle, rgba(193, 18, 31, 0.2), transparent);
            animation-delay: 0s;
        }

        .orb-2 {
            top: 60%; right: -10%;
            width: 500px; height: 500px;
            background: radial-gradient(circle, rgba(212,168,83,0.15), transparent);
            animation-delay: -5s;
        }

        @keyframes floatOrb {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(100px, -100px) scale(1.2); }
        }

        .section-wrapper {
            max-width: 1100px;
            margin: 0 auto;
            padding: 0.5rem 3rem;
            position: relative;
            z-index: 1;
        }

        /* ── Cinematic Section Titles ── */
        .cinematic-title-wrapper {
            display: flex;
            align-items: center;
            justify-content: center;
            height: clamp(4rem, 10vw, 8rem);
            margin-bottom: 0;
            text-align: center;
        }

        .cinematic-title {
            font-family: 'Playfair Display', serif;
            font-size: clamp(3rem, 8vw, 6rem);
            font-weight: 400;
            color: #C1121F;
            line-height: 1;
            letter-spacing: -0.05em;
            text-transform: uppercase;
            margin: 0;
            text-shadow:
                0 0 60px rgba(193, 18, 31, 0.25),
                0 4px 20px rgba(0,0,0,0.5);
            transform: scaleY(1.6) scaleX(0.85);
            transform-origin: center center;
        }

        .read-section-title {
            padding-top: 2.5rem !important;
            padding-bottom: 0 !important;
        }

        .read-title-wrapper {
            height: clamp(3rem, 7vw, 5.5rem) !important;
        }

        /* ── Cards — Rich 3D Glassmorphism ── */
        .input-card, .output-card, .slider-wrap {
            background: rgba(15, 12, 11, 0.5);
            backdrop-filter: blur(40px);
            -webkit-backdrop-filter: blur(40px);
            border: 1px solid rgba(212,168,83,0.15);
            border-top: 1px solid rgba(212,168,83,0.3);
            border-left: 1px solid rgba(212,168,83,0.25);
            border-radius: 24px;
            padding: 3.5rem;
            margin-bottom: 2rem;
            transition: all 0.6s cubic-bezier(0.16, 1, 0.3, 1);
            box-shadow:
                0 30px 80px rgba(0,0,0,0.6),
                inset 0 1px 0 rgba(255,255,255,0.05);
            position: relative;
            transform-style: preserve-3d;
            perspective: 1000px;
        }

        /* Warm inner glow */
        .input-card::before, .output-card::before, .slider-wrap::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            border-radius: 24px;
            background: linear-gradient(135deg, rgba(212,168,83,0.05) 0%, transparent 50%, rgba(193, 18, 31, 0.02) 100%);
            pointer-events: none;
            z-index: 0;
        }

        /* Interactive hover state */
        .input-card:hover, .output-card:hover, .slider-wrap:hover {
            border-color: rgba(212,168,83,0.4);
            box-shadow:
                0 50px 100px rgba(0,0,0,0.8),
                0 0 50px rgba(212,168,83,0.1);
            transform: translateY(-8px) rotateX(2deg) scale(1.01);
        }

        .input-card:hover::after, .output-card:hover::after, .slider-wrap:hover::after { opacity: 1; }

        .input-card > *, .output-card > *, .slider-wrap > * {
            position: relative;
            z-index: 1;
        }

        .input-card {
            background: transparent !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
            border: none !important;
            box-shadow: none !important;
            padding: 0 3.5rem 1rem !important;
        }

        .input-card::before,
        .input-card::after {
            display: none !important;
        }

        .slider-wrap {
            background: transparent !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
            border: none !important;
            box-shadow: none !important;
        }

        .slider-wrap::before,
        .slider-wrap::after {
            display: none !important;
        }

        /* ── Gradio Root Overrides for Pure Transparency ── */
        .gradio-container {
            --background-fill-primary: transparent !important;
            --background-fill-secondary: transparent !important;
            --block-background-fill: transparent !important;
            --input-background-fill: transparent !important;
            --input-background-fill-focus: transparent !important;
            --block-border-width: 0px !important;
            --block-border-color: transparent !important;
            --panel-background-fill: transparent !important;
            --shadow-drop: none !important;
            --shadow-inset: none !important;
        }

        /* ── Cinematic Textbox Design ── */
        #prompt_box, #story_box,
        #prompt_box > div, #story_box > div,
        #prompt_box .wrap, #story_box .wrap,
        #prompt_box .container, #story_box .container,
        #prompt_box .form, #story_box .form,
        #prompt_box .block, #story_box .block,
        #prompt_box .input-container, #story_box .input-container,
        #prompt_box label, #story_box label {
            border: none !important;
            box-shadow: none !important;
        }

        #prompt_box textarea, #story_box textarea {
            font-family: 'Playfair Display', serif !important;
            font-size: 1.6rem !important;
            font-weight: 400 !important;
            font-style: italic !important;
            color: #F0ECE4 !important;
            border: none !important;
            border-bottom: 2px solid rgba(212,168,83,0.2) !important;
            border-radius: 0 !important;
            padding: 1rem 0 !important;
            box-shadow: none !important;
            resize: none !important;
            line-height: 1.6 !important;
            transition: all 0.5s ease !important;
            -ms-overflow-style: none !important;
            scrollbar-width: none !important;
            scrollbar-color: transparent transparent !important;
            color-scheme: dark !important;
            overflow-y: hidden !important;
        }

        #prompt_box textarea {
            appearance: none !important;
            -webkit-appearance: none !important;
            display: block !important;
            min-height: 0 !important;
            height: 4.25rem !important;
            max-height: 4.25rem !important;
            overflow: hidden !important;
        }

        #prompt_box textarea::-webkit-scrollbar, #story_box textarea::-webkit-scrollbar,
        #prompt_box *::-webkit-scrollbar, #story_box *::-webkit-scrollbar {
            display: none !important;
            width: 0 !important;
            height: 0 !important;
        }

        #prompt_box textarea:focus, #story_box textarea:focus {
            border-bottom-color: rgba(212,168,83,1) !important;
            box-shadow: 0 10px 20px -10px rgba(212,168,83,0.3) !important;
            outline: none !important;
        }

        #prompt_box textarea::placeholder, #story_box textarea::placeholder {
            color: rgba(240, 236, 228, 0.3) !important;
        }

        /* ── Absolute Gradio Background Removal ── */
        #prompt_box *, #story_box * {
            background: transparent !important;
            background-color: transparent !important;
            box-shadow: none !important;
            border: none !important;
        }
        
        #length_slider > div, #length_slider .wrap, #length_slider .container, #length_slider .form, #length_slider fieldset, #length_slider .box {
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }

        /* ── Cinematic Custom Labels ── */
        .custom-input-label {
            margin-bottom: 1rem !important;
            display: flex !important;
            align-items: center !important;
            gap: 1rem !important;
        }

        .custom-input-label .label-text {
            font-family: 'Outfit', sans-serif !important;
            font-size: 0.85rem !important;
            font-weight: 300 !important;
            letter-spacing: 5px !important;
            text-transform: uppercase !important;
            color: rgba(212,168,83, 0.9) !important;
            text-shadow: 0 0 10px rgba(212,168,83,0.3) !important;
        }
        
        .custom-input-label::before {
            content: '' !important;
            width: 30px !important;
            height: 1px !important;
            background: linear-gradient(90deg, rgba(212,168,83,0.8), transparent) !important;
        }

        /* ── Controls Row ── */
        .controls-row {
            display: flex !important;
            align-items: center !important;
            gap: 2rem !important;
            margin: 0 !important;
            padding: 0 !important;
            border: none !important;
        }

        .slider-wrap {
            flex: 1;
            padding: 1rem;
        }

        .feature-wrap {
            width: 100%;
            padding: 0 3.5rem 1.5rem !important;
        }

        /* ── Cinematic Slider ── */
        #length_slider,
        #length_slider *,
        #length_slider > div,
        #length_slider .wrap,
        #length_slider .container,
        #length_slider .form,
        #length_slider .block {
            background: transparent !important;
            background-color: transparent !important;
            background-image: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
        }

        #length_slider input[type="range"] {
            -webkit-appearance: none;
            width: 100%;
            background: transparent !important;
        }

        #mode_selector,
        #mode_selector *,
        #mode_selector > div,
        #mode_selector .wrap,
        #mode_selector .container,
        #mode_selector .form,
        #mode_selector .block {
            background: transparent !important;
            background-color: transparent !important;
            background-image: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
        }

        #mode_selector label {
            display: inline-flex !important;
            align-items: center !important;
            gap: 0.65rem !important;
            min-width: 120px !important;
            min-height: 44px !important;
            padding: 0.6rem 0.85rem !important;
            border: 1px solid rgba(212,168,83,0.22) !important;
            color: var(--text-secondary) !important;
            font-family: 'Outfit', sans-serif !important;
            font-size: 0.85rem !important;
            letter-spacing: 3px !important;
            text-transform: uppercase !important;
            cursor: pointer !important;
            transition: border-color 0.25s ease, color 0.25s ease, box-shadow 0.25s ease !important;
        }

        #mode_selector label:hover {
            border-color: rgba(212,168,83,0.6) !important;
            color: var(--text-primary) !important;
            box-shadow: 0 0 18px rgba(212,168,83,0.12) !important;
        }

        #mode_selector input[type="radio"] {
            appearance: none !important;
            -webkit-appearance: none !important;
            width: 18px !important;
            height: 18px !important;
            flex: 0 0 18px !important;
            border: 1px solid rgba(212,168,83,0.45) !important;
            border-radius: 2px !important;
            background: transparent !important;
            position: relative !important;
            margin: 0 !important;
        }

        #mode_selector input[type="radio"]:checked {
            background: rgba(212,168,83,0.95) !important;
            border-color: rgba(212,168,83,1) !important;
            box-shadow: 0 0 16px rgba(212,168,83,0.45) !important;
        }

        #mode_selector input[type="radio"]:checked::after {
            content: "✓" !important;
            position: absolute !important;
            inset: -4px 0 0 2px !important;
            color: #060608 !important;
            font-size: 16px !important;
            font-weight: 700 !important;
            line-height: 18px !important;
        }

        #mode_selector > div,
        #mode_selector fieldset,
        #mode_selector .wrap {
            display: flex !important;
            align-items: center !important;
            gap: 1rem !important;
            flex-wrap: wrap !important;
        }
        
        #length_slider input[type="range"]::-webkit-slider-runnable-track {
            width: 100%;
            height: 2px;
            background: rgba(240, 236, 228, 0.2);
            border: none;
        }
        
        #length_slider input[type="range"]::-webkit-slider-thumb {
            -webkit-appearance: none;
            height: 16px;
            width: 16px;
            border-radius: 50%;
            background: rgba(212,168,83,1);
            margin-top: -7px;
            cursor: pointer;
            box-shadow: 0 0 15px rgba(212,168,83,0.8);
            transition: all 0.3s ease;
        }
        
        #length_slider input[type="range"]::-webkit-slider-thumb:hover {
            transform: scale(1.3);
            box-shadow: 0 0 25px rgba(212,168,83,1);
        }

        #length_slider input[type="number"] {
            background: transparent !important;
            border: 1px solid rgba(212,168,83,0.3) !important;
            color: #F0ECE4 !important;
            font-family: 'Outfit', sans-serif !important;
        }

        /* ── Generate Button — Cinematic ── */
        #create_btn {
            min-width: 240px;
            align-self: center;
        }

        #create_btn, #create_btn.primary, #create_btn button, button#create_btn, #create_btn .primary {
            background: linear-gradient(135deg, rgba(193, 18, 31, 0.9) 0%, rgba(138, 9, 20, 1) 100%) !important;
            color: #F0ECE4 !important;
            border: 1px solid rgba(212,168,83,0.4) !important;
            border-radius: 50px !important;
            padding: 1.2rem 3rem !important;
            font-family: 'Outfit', sans-serif !important;
            font-weight: 400 !important;
            font-size: 0.9rem !important;
            letter-spacing: 4px !important;
            text-transform: uppercase !important;
            cursor: pointer !important;
            transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1) !important;
            box-shadow:
                0 10px 30px rgba(193, 18, 31, 0.4),
                inset 0 1px 0 rgba(255,255,255,0.2) !important;
            position: relative;
            overflow: hidden;
        }

        #create_btn::before, #create_btn button::before {
            content: '';
            position: absolute;
            top: 0; left: -100%;
            width: 100%; height: 100%;
            background: linear-gradient(90deg, transparent, rgba(212,168,83,0.2), transparent);
            transition: all 0.6s ease;
        }

        #create_btn:hover, #create_btn.primary:hover, #create_btn button:hover, #create_btn .primary:hover {
            transform: translateY(-3px) scale(1.02) !important;
            box-shadow:
                0 15px 40px rgba(193, 18, 31, 0.6),
                0 0 20px rgba(212,168,83,0.4),
                inset 0 1px 0 rgba(255,255,255,0.4) !important;
            border-color: rgba(212,168,83,0.8) !important;
        }
        
        #create_btn:hover::before, #create_btn button:hover::before {
            left: 100%;
        }

        #create_btn:active, #create_btn button:active {
            transform: translateY(0) scale(0.98) !important;
        }

        /* ── Story Output — Glassmorphism ── */
        .output-card {
            background: transparent !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
            border: none !important;
            border-radius: 0 !important;
            padding: 0 2.5rem 1.5rem;
            margin-top: 0;
            position: relative;
            overflow: visible;
            transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
            box-shadow: none !important;
        }

        .output-card::before {
            display: none !important;
        }

        #story_box {
            background: transparent !important;
            border: none !important;
            border-radius: 0 !important;
            padding: 0 !important;
        }

        #story_box textarea {
            background-color: transparent !important;
            border: none !important;
            border-radius: 0 !important;
            color: var(--text-primary) !important;
            font-family: 'Playfair Display', serif !important;
            font-size: 1.15rem !important;
            font-weight: 400 !important;
            line-height: 2 !important;
            padding: 1rem 0 !important;
            box-shadow: none !important;
            width: 100% !important;
            min-height: 260px !important;
            max-height: 520px !important;
            overflow-y: auto !important;
            resize: vertical !important;
            scrollbar-width: thin !important;
            scrollbar-color: rgba(212,168,83,0.65) rgba(20,16,14,0.35) !important;
        }

        #story_box textarea::-webkit-scrollbar {
            display: block !important;
            width: 10px !important;
            background: rgba(20,16,14,0.35) !important;
        }

        #story_box textarea::-webkit-scrollbar-thumb {
            background: rgba(212,168,83,0.65) !important;
            border-radius: 999px !important;
        }

        .gradio-container #story_box,
        .gradio-container #story_box *,
        .gradio-container #story_box textarea,
        .gradio-container #story_box textarea:focus,
        .gradio-container #story_box textarea:hover,
        .gradio-container #story_box textarea:active {
            background: transparent !important;
            background-color: transparent !important;
            background-image: none !important;
            border: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            outline: none !important;
        }

        /* ── Footer ── */
        .custom-footer {
            text-align: center;
            padding: 4rem 2rem 3rem;
            border-top: 1px solid rgba(212,168,83,0.08);
            margin-top: 4rem;
        }

        .custom-footer .footer-brand {
            font-family: 'Playfair Display', serif;
            font-size: clamp(3.4rem, 9vw, 8rem);
            font-weight: 400;
            color: #C1121F;
            line-height: 0.9;
            opacity: 0.95;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 1.8rem;
            text-shadow:
                0 0 70px rgba(193,18,31,0.32),
                0 4px 32px rgba(0,0,0,0.55);
            transform: scaleY(1.45) scaleX(0.88);
            transform-origin: center center;
        }

        .custom-footer p {
            display: none;
            font-family: 'Inter', sans-serif;
            font-size: 0.72rem;
            font-weight: 300;
            color: var(--text-muted);
            letter-spacing: 1px;
            line-height: 1.9;
        }

        .footer-summary {
            font-family: 'Playfair Display', serif;
            font-size: 1.05rem;
            font-style: italic;
            font-weight: 300;
            color: rgba(176,132,83,0.88);
            letter-spacing: 0.4px;
            line-height: 1.8;
            max-width: 820px;
            margin: 0 auto;
        }

        .how-it-works {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 1rem;
            max-width: 900px;
            margin: 1.5rem auto 0;
            text-align: left;
        }

        .how-step {
            border-top: 1px solid rgba(139,90,43,0.42);
            padding-top: 1rem;
        }

        .how-step strong {
            display: block;
            font-family: 'Outfit', sans-serif;
            font-size: 0.78rem;
            font-weight: 500;
            color: rgba(176,111,46,0.95);
            letter-spacing: 3px;
            text-transform: uppercase;
            margin-bottom: 0.45rem;
        }

        .how-step span {
            display: block;
            font-family: 'Inter', sans-serif;
            font-size: 0.82rem;
            font-weight: 300;
            color: rgba(178,154,126,0.88);
            letter-spacing: 0.5px;
            line-height: 1.7;
        }

        /* ═══════════════════════════════════════════
           GRADIO OVERRIDES
           ═══════════════════════════════════════════ */
        .gradio-container .wrap,
        .gradio-container .container,
        .gradio-container .gr-block,
        .gradio-container .gr-panel,
        .gradio-container .gr-form,
        .gradio-container .gr-box {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }

        .gradio-container .gr-block {
            padding: 0 !important;
            margin: 0 !important;
        }

        .gradio-container .gap,
        .gradio-container .contain,
        .gradio-container .form {
            gap: 0 !important;
        }

        /* Slider text colors */
        .slider-wrap span,
        .slider-wrap input[type="number"] {
            color: var(--text-secondary) !important;
            font-family: 'Outfit', sans-serif !important;
        }

        .slider-wrap input[type="number"] {
            background: var(--bg-secondary) !important;
            border: 1px solid var(--border-subtle) !important;
            border-radius: 6px !important;
        }

        /* ═══════════════════════════════════════════
           RESPONSIVE
           ═══════════════════════════════════════════ */
        @media (max-width: 900px) {
            .hero-section { min-height: 85vh; }
            .hero-content-left { max-width: 90%; padding: 0 2rem 3rem; }
            .hero-title { font-size: clamp(3.5rem, 16vw, 8rem); }
            .hero-nav { padding: 1.2rem 1.5rem; }
            .hero-nav-links { gap: 1.5rem; }
            .hero-nav-links a { font-size: 0.72rem; }
            .hero-depth-badge { right: 2rem; bottom: 3rem; }
            .section-wrapper { padding: 3rem 1.5rem; }
            .input-card { padding: 1.5rem; border-radius: 14px; }
            .controls-row { flex-direction: column !important; }
            #create_btn { min-width: 100%; }
            .slider-wrap { width: 100%; }
            .output-card { padding: 1.5rem; border-radius: 14px; }
            .how-it-works { grid-template-columns: 1fr; }
        }

        @media (max-width: 600px) {
            .hero-nav-links { display: none; }
            .hero-content-left { max-width: 100%; padding: 0 1.5rem 2.5rem; }
            .hero-title { font-size: clamp(2.8rem, 18vw, 5rem); }
            .hero-depth-badge { display: none; }
            .hero-rays { display: none; }
        }

        /* ── Loading animation — golden shimmer ── */
        @keyframes shimmer {
            0% { background-position: -200% 0; }
            100% { background-position: 200% 0; }
        }

        /* Final prompt-only reset: remove Gradio's filled rounded textarea panel. */
        .gradio-container #prompt_box,
        .gradio-container #prompt_box *,
        .gradio-container #prompt_box textarea,
        .gradio-container #prompt_box textarea:focus,
        .gradio-container #prompt_box textarea:hover,
        .gradio-container #prompt_box textarea:active {
            background: transparent !important;
            background-color: transparent !important;
            background-image: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            outline: none !important;
        }

        .gradio-container #prompt_box textarea {
            border: 0 !important;
            border-bottom: 2px solid rgba(212,168,83,0.85) !important;
            min-height: 4.25rem !important;
            height: 4.25rem !important;
            max-height: 4.25rem !important;
            padding: 0.65rem 0 0.85rem !important;
            overflow: hidden !important;
        }

        .generating #story_box textarea {
            background: linear-gradient(
                90deg,
                transparent 25%,
                var(--accent-glow) 50%,
                transparent 75%
            ) !important;
            background-size: 200% 100% !important;
            animation: shimmer 2s infinite !important;
        }
"""

def create_ui():
    hero_bg = get_hero_image_base64()

    with gr.Blocks() as demo:

        # ─── HERO SECTION — 3D Parallax ─────────────────────────
        gr.HTML(f"""
            <div class="hero-section">
                <div class="hero-bg" style="background-image: url('{hero_bg}');"></div>

                <!-- Volumetric light rays -->
                <div class="hero-rays"></div>

                <!-- Floating ambient particles -->
                <div class="hero-particles">
                    <div class="particle"></div>
                    <div class="particle"></div>
                    <div class="particle"></div>
                    <div class="particle"></div>
                    <div class="particle"></div>
                    <div class="particle"></div>
                </div>






                <!-- Centered hero content -->
                <div class="hero-content-left">
                    <div class="hero-title-wrapper">
                        <h1 class="hero-title">CUSTOM</h1>
                    </div>
                    <div class="hero-description">
                        <p>We do not write to entertain the ordinary. We dictate realities far beyond average comprehension. An exclusive realm where words bend worlds.</p>
                    </div>
                </div>

                <!-- Scroll mouse icon -->
                <div class="scroll-icon-container">
                    <svg class="mouse-icon" width="40" height="60" viewBox="0 0 40 60" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <rect x="10" y="5" width="20" height="30" rx="10" stroke="rgba(240, 236, 228, 0.7)" stroke-width="2" opacity="0.7"/>
                      <rect class="wheel" x="18" y="12" width="4" height="8" rx="2" stroke="rgba(240, 236, 228, 0.7)" stroke-width="2" opacity="0.7"/>
                      <path class="arrow-1" d="M12 42L20 48L28 42" stroke="rgba(240, 236, 228, 0.7)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
                      <path class="arrow-2" d="M12 48L20 54L28 48" stroke="rgba(240, 236, 228, 0.7)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
                    </svg>
                </div>
            </div>
        """)

        # ─── MAIN CONTENT ──────────────────────────
        with gr.Column(elem_id="main-content"):
            gr.HTML("""
                <div class="ambient-objects">
                    <div class="ambient-orb orb-1"></div>
                    <div class="ambient-orb orb-2"></div>
                </div>
                <div class="section-wrapper" style="padding-top: 4rem; padding-bottom: 0;">
                    <div class="cinematic-title-wrapper">
                        <h2 class="cinematic-title">COMPOSE</h2>
                    </div>
                </div>
            """)

            with gr.Column(elem_classes=["section-wrapper"]):
                with gr.Column(elem_classes=["slider-wrap", "feature-wrap"]):
                    gr.HTML("""
                        <div class="custom-input-label">
                            <span class="label-text">Feature</span>
                        </div>
                    """)
                    mode = gr.Radio(
                        choices=["Story", "Poem", "Rizz"],
                        value="Story",
                        show_label=False,
                        container=False,
                        elem_id="mode_selector"
                    )

                with gr.Column(elem_classes=["input-card"]):
                    gr.HTML("""
                        <div class="custom-input-label">
                            <span class="label-text">Your Prompt</span>
                        </div>
                    """)
                    prompt = gr.Textbox(
                        show_label=False,
                        placeholder="A wanderer discovers a forgotten library beneath the city...",
                        lines=1,
                        container=False,
                        elem_id="prompt_box"
                    )

                with gr.Row(elem_classes=["controls-row"]):
                    with gr.Column(elem_classes=["slider-wrap"]):
                        gr.HTML("""
                            <div class="custom-input-label">
                                <span class="label-text">Length</span>
                            </div>
                        """)
                        length = gr.Slider(
                            minimum=0,
                            maximum=1000,
                            value=250,
                            step=50,
                            show_label=False,
                            container=False,
                            elem_id="length_slider"
                        )

                    with gr.Column():
                        generate_btn = gr.Button(
                            "Create",
                            variant="primary",
                            elem_id="create_btn"
                        )

                gr.HTML("""
                    <div class="section-wrapper read-section-title">
                        <div class="cinematic-title-wrapper read-title-wrapper">
                            <h2 class="cinematic-title">READ</h2>
                        </div>
                    </div>
                """)

                with gr.Column(elem_classes=["output-card"]):
                    gr.HTML("""
                        <div class="custom-input-label">
                            <span class="label-text">Your Creation</span>
                        </div>
                    """)
                    output = gr.Textbox(
                        show_label=False,
                        lines=14,
                        container=False,
                        elem_id="story_box"
                    )

                generate_btn.click(
                    fn=generate_content,
                    inputs=[mode, prompt, length],
                    outputs=output
                )

                gr.HTML("""
                    <div class="custom-footer">
                        <div class="footer-brand">How It Works</div>
                        <div class="footer-summary">Choose your spell, feed it a spark, and let the model shape it into words with structure and style.</div>
                        <div class="how-it-works">
                            <div class="how-step">
                                <strong>Pick</strong>
                                <span>Select Story, Poem, or Rizz to set the creative direction.</span>
                            </div>
                            <div class="how-step">
                                <strong>Prompt</strong>
                                <span>Drop in a mood, character, place, feeling, or one-line situation.</span>
                            </div>
                            <div class="how-step">
                                <strong>Create</strong>
                                <span>Adjust the length and receive a shaped result ready to read or refine.</span>
                            </div>
                        </div>
                        <p>Each story is uniquely generated from your imagination<br>
                        Embrace the unexpected · Share your creations</p>
                    </div>
                """)

    return demo, APP_CSS
