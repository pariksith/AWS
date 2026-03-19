import gradio as gr
from app.Story_Generator import generate_story

def create_ui():
    with gr.Blocks(
        theme=gr.themes.Monochrome(),
        css="""
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500&family=Montserrat:wght@300;400&display=swap');
        
        * {
            box-sizing: border-box;
        }
        
        body {
            margin: 0;
            padding: 0;
            background: linear-gradient(to bottom, #fafafa 0%, #ffffff 100%) !important;
        }
        
        .gradio-container {
            max-width: 100% !important;
            width: 100vw !important;
            margin: 0 !important;
            padding: 0 !important;
            background: linear-gradient(to bottom, #fafafa 0%, #ffffff 100%) !important;
        }
        
        #main-wrapper {
            width: 100%;
            min-height: 100vh;
            padding: 4rem 8rem;
            background: linear-gradient(to bottom, #fafafa 0%, #ffffff 100%);
        }
        
        #main-header {
            text-align: center;
            margin: 2rem 0 5rem 0;
            border-bottom: 1px solid #000000;
            padding-bottom: 3rem;
        }
        
        #main-header h1 {
            font-family: 'Cormorant Garamond', serif;
            font-size: 4.5rem;
            font-weight: 300;
            color: #000000;
            margin: 0;
            letter-spacing: 12px;
            line-height: 1.2;
        }
        
        #main-header p {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.8rem;
            font-weight: 300;
            color: #666666;
            margin-top: 1.5rem;
            letter-spacing: 4px;
            text-transform: uppercase;
        }
        
        .content-wrapper {
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 2rem;
        }
        
        .input-section {
            margin: 3rem 0;
        }
        
        label {
            font-family: 'Montserrat', sans-serif !important;
            font-size: 0.75rem !important;
            font-weight: 400 !important;
            color: #000000 !important;
            letter-spacing: 2px !important;
            text-transform: uppercase !important;
            margin-bottom: 1rem !important;
            display: block !important;
        }
        
        .prompt-box textarea {
            background-color: #ffffff !important;
            border: none !important;
            border-bottom: 2px solid #000000 !important;
            border-radius: 0 !important;
            color: #000000 !important;
            font-family: 'Cormorant Garamond', serif !important;
            font-size: 1.2rem !important;
            font-weight: 400 !important;
            padding: 1.5rem 0 !important;
            box-shadow: none !important;
            transition: all 0.3s ease !important;
            width: 100% !important;
        }
        
        .prompt-box textarea:focus {
            border-bottom: 2px solid #000000 !important;
            box-shadow: none !important;
            background-color: #fafafa !important;
        }
        
        .prompt-box textarea::placeholder {
            color: #cccccc !important;
            font-style: italic !important;
        }
        
        .story-output textarea {
            background-color: #fafafa !important;
            border: 1px solid #e0e0e0 !important;
            border-radius: 0 !important;
            color: #1a1a1a !important;
            font-family: 'Cormorant Garamond', serif !important;
            font-size: 1.1rem !important;
            font-weight: 400 !important;
            line-height: 2 !important;
            padding: 3rem !important;
            box-shadow: none !important;
            width: 100% !important;
        }
        
        .controls-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 4rem;
            margin: 4rem 0;
            padding: 2rem 0;
            border-top: 1px solid #e0e0e0;
            border-bottom: 1px solid #e0e0e0;
        }
        
        .slider-container {
            flex: 1;
        }
        
        .slider-container input[type="range"] {
            accent-color: #000000 !important;
            width: 100% !important;
        }
        
        .button-container {
            flex: 0 0 auto;
        }
        
        .button-container button {
            background-color: #000000 !important;
            color: #ffffff !important;
            border: 2px solid #000000 !important;
            border-radius: 0 !important;
            padding: 1.2rem 5rem !important;
            font-family: 'Montserrat', sans-serif !important;
            font-weight: 400 !important;
            font-size: 0.75rem !important;
            letter-spacing: 4px !important;
            text-transform: uppercase !important;
            cursor: pointer !important;
            transition: all 0.4s ease !important;
            box-shadow: none !important;
            white-space: nowrap !important;
        }
        
        .button-container button:hover {
            background-color: #ffffff !important;
            color: #000000 !important;
            border: 2px solid #000000 !important;
            box-shadow: 0 0 0 1px #000000 !important;
        }
        
        #footer {
            text-align: center;
            margin-top: 5rem;
            padding: 3rem 0;
            border-top: 1px solid #e0e0e0;
        }
        
        #footer p {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.7rem;
            font-weight: 300;
            color: #999999;
            font-style: italic;
            letter-spacing: 1px;
            line-height: 1.8;
        }
        
        /* Remove gradio gaps */
        .contain { gap: 0 !important; }
        .block { border: none !important; }
        
        /* Full width rows */
        .row {
            width: 100% !important;
            gap: 0 !important;
        }
        
        @media (max-width: 1200px) {
            #main-wrapper {
                padding: 3rem 4rem;
            }
            
            .controls-row {
                flex-direction: column;
                gap: 2rem;
            }
            
            .button-container {
                width: 100%;
                text-align: center;
            }
            
            .button-container button {
                width: 100%;
            }
        }
        """
    ) as demo:
        
        with gr.Column(elem_id="main-wrapper"):
            gr.HTML("""
                <div id="main-header">
                    <h1>STORY</h1>
                    <p>Artificial Intelligence · Creative Writing · Infinite Possibilities</p>
                </div>
            """)
            
            with gr.Column(elem_classes=["content-wrapper"]):
                with gr.Column(elem_classes=["input-section"]):
                    prompt = gr.Textbox(
                        label="Your Prompt",
                        placeholder="A wanderer discovers a forgotten library beneath the city...",
                        lines=3,
                        elem_classes=["prompt-box"]
                    )
                
                with gr.Row(elem_classes=["controls-row"]):
                    with gr.Column(elem_classes=["slider-container"]):
                        length = gr.Slider(
                            minimum=150,
                            maximum=400,
                            value=250,
                            step=50,
                            label="Story Length",
                        )
                    
                    with gr.Column(elem_classes=["button-container"]):
                        generate_btn = gr.Button("Create Story", variant="primary")
                
                with gr.Column(elem_classes=["input-section"]):
                    output = gr.Textbox(
                        label="Your Story",
                        lines=16,
                        elem_classes=["story-output"]
                    )
                
                generate_btn.click(
                    fn=generate_story,
                    inputs=[prompt, length],
                    outputs=output
                )
                
                gr.HTML("""
                    <div id="footer">
                        <p>Each story is uniquely generated from your imagination<br>Embrace the unexpected · Share your creations</p>
                    </div>
                """)
    
    return demo
