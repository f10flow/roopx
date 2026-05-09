import os
import time
import gradio as gr
import roop.globals
import roop.metadata
import roop.utilities as util
import ui.globals as uii

from ui.tabs.faceswap_tab import faceswap_tab
from ui.tabs.livecam_tab import livecam_tab
from ui.tabs.facemgr_tab import facemgr_tab
from ui.tabs.extras_tab import extras_tab
from ui.tabs.settings_tab import settings_tab

roop.globals.keep_fps = None
roop.globals.keep_frames = None
roop.globals.skip_audio = None
roop.globals.use_batch = None


def prepare_environment():
    roop.globals.output_path = os.path.abspath(os.path.join(os.getcwd(), "output"))
    os.makedirs(roop.globals.output_path, exist_ok=True)
    if not roop.globals.CFG.use_os_temp_folder:
        os.environ["TEMP"] = os.environ["TMP"] = os.path.abspath(os.path.join(os.getcwd(), "temp"))
    os.makedirs(os.environ["TEMP"], exist_ok=True)
    os.environ["GRADIO_TEMP_DIR"] = os.environ["TEMP"]
    os.environ['GRADIO_ANALYTICS_ENABLED'] = '0'


def run():
    from roop.core import decode_execution_providers, set_display_ui

    prepare_environment()

    set_display_ui(show_msg)
    if roop.globals.CFG.provider == "cuda" and util.has_cuda_device() == False:
       roop.globals.CFG.provider = "cpu"

    roop.globals.execution_providers = decode_execution_providers([roop.globals.CFG.provider])
    gputype = util.get_device()
    if gputype == 'cuda':
        util.print_cuda_info()
        
    print(f'Using provider {roop.globals.execution_providers} - Device:{gputype}')
    
    run_server = True
    uii.ui_restart_server = False

    # Enhanced CSS for modern look
    mycss = """
        /* Base resets */
        span { color: var(--block-info-text-color) }
        
        #fixedheight {
            max-height: 238.4px;
            overflow-y: auto !important;
        }
        .image-container.svelte-1l6wqyv { height: 100% }

        /* Header branding */
        #app-header {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            border-radius: 12px;
            padding: 16px 24px;
            margin-bottom: 8px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        }
        #app-header h1 {
            color: #e94560 !important;
            font-size: 1.8rem !important;
            font-weight: 700 !important;
            letter-spacing: 1px;
            margin: 0;
        }
        #app-header .version-badge {
            display: inline-block;
            background: #e94560;
            color: white;
            padding: 2px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            margin-left: 8px;
            vertical-align: middle;
        }
        #versions {
            color: var(--block-info-text-color);
            font-size: 0.8rem;
            opacity: 0.7;
        }

        /* Tab styling */
        .tab-nav button {
            font-weight: 600;
            font-size: 0.9rem;
            border-radius: 8px 8px 0 0 !important;
            transition: all 0.2s ease;
        }
        .tab-nav button.selected {
            background: var(--color-accent) !important;
            color: white !important;
        }

        /* Buttons */
        button.primary {
            background: linear-gradient(135deg, #e94560, #c73652) !important;
            border: none !important;
            font-weight: 600 !important;
            transition: transform 0.1s ease, box-shadow 0.1s ease !important;
        }
        button.primary:hover {
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(233, 69, 96, 0.4) !important;
        }
        button.secondary {
            border: 1px solid var(--color-accent) !important;
            font-weight: 600 !important;
            transition: all 0.2s ease !important;
        }
        button.stop {
            background: linear-gradient(135deg, #d32f2f, #b71c1c) !important;
        }

        /* Gallery enhancements */
        .gallery-item:hover { transform: scale(1.04); transition: transform 0.2s ease; }

        /* Status bar */
        #status-bar {
            background: var(--block-background-fill);
            border: 1px solid var(--block-border-color);
            border-radius: 8px;
            padding: 8px 16px;
            font-size: 0.85rem;
        }

        /* Accordion */
        .accordion > .label-wrap {
            font-weight: 600;
            background: var(--block-background-fill);
            border-radius: 8px;
        }

        /* Progress enhancements */
        .progress-bar { border-radius: 8px; }

        /* File upload area */
        .file-preview { border-radius: 10px; }
        
        /* Scrollbars */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: var(--color-accent); border-radius: 3px; }
        
        /* Tooltip */
        .tooltip { font-size: 0.8rem; }
        
        /* Slider tracks */
        input[type=range]::-webkit-slider-thumb {
            background: #e94560;
        }
    """

    while run_server:
        server_name = roop.globals.CFG.server_name
        if server_name is None or len(server_name) < 1:
            server_name = None
        server_port = roop.globals.CFG.server_port
        if server_port <= 0:
            server_port = None
        ssl_verify = False if server_name == '0.0.0.0' else True
        with gr.Blocks(
            title=f'{roop.metadata.name} {roop.metadata.version}',
            theme=roop.globals.CFG.selected_theme,
            css=mycss,
            delete_cache=(60, 86400)
        ) as ui:
            with gr.Row(elem_id="app-header", variant='compact'):
                gr.HTML(
                    f'<h1>🎭 {roop.metadata.name} <span class="version-badge">v{roop.metadata.version}</span></h1>'
                )
                gr.HTML(util.create_version_html(), elem_id="versions")
            faceswap_tab()
            livecam_tab()
            facemgr_tab()
            extras_tab()
            settings_tab()
        launch_browser = roop.globals.CFG.launch_browser

        uii.ui_restart_server = False
        try:
            ui.queue().launch(
                inbrowser=launch_browser,
                server_name=server_name,
                server_port=server_port,
                share=True,
                ssl_verify=ssl_verify,
                prevent_thread_lock=True,
                show_error=True
            )
        except Exception as e:
            print(f'Exception {e} when launching Gradio Server!')
            uii.ui_restart_server = True
            run_server = False
        try:
            while uii.ui_restart_server == False:
                time.sleep(1.0)
        except (KeyboardInterrupt, OSError):
            print("Keyboard interruption in main thread... closing server.")
            run_server = False
        ui.close()


def show_msg(msg: str):
    gr.Info(msg)
