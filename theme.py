import subprocess

def is_dark_mode():
    try:
        result = subprocess.run(['defaults', 'read', '-g', 'AppleInterfaceStyle'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return 'Dark' in result.stdout
    except Exception:
        return False

# Color Palettes
DARK_THEME = {
    'is_dark': True,
    'window_bg': '#1E1E1E',
    'editor_bg': '#1E1E1E',
    'editor_fg': '#E6E6E6',
    
    # Highlighter
    'hl_keyword': '#FF7B72',
    'hl_string': '#A5D6FF',
    'hl_comment': '#8B949E',
    'hl_number': '#79C0FF',
    'hl_function': '#D2A8FF',
    'hl_builtin': '#79C0FF',
    'hl_class': '#FFA657',
    'hl_decorator': '#D2A8FF',
    'hl_self': '#FF7B72',
    'hl_type': '#58A6FF',
    
    # Line number area
    'line_num_bg': '#1E1E1E',
    'line_num_fg': '#858585',
    'line_num_current': '#2A2D32',
    
    # Output Pane
    'output_bg': '#1A1A1A',
    'output_fg': '#A5D6FF',
    'output_border': '#333333',
    
    # Palette
    'palette_bg': '#1E1E1E',
    'palette_border': '#333333',
    'palette_input_bg': '#2D2D2D',
    'palette_input_fg': '#FFFFFF',
    'palette_list_bg': '#1E1E1E',
    'palette_list_fg': '#FFFFFF',
    'palette_selected': '#264F78',
    'palette_selected_fg': '#FFFFFF',
    'sb_handle': '#4E4E4E',
    'sb_handle_hover': '#686868'
}

LIGHT_THEME = {
    'is_dark': False,
    'window_bg': '#F6F8FA',
    'editor_bg': '#FFFFFF',
    'editor_fg': '#24292E',
    
    # Highlighter
    'hl_keyword': '#D73A49',
    'hl_string': '#032F62',
    'hl_comment': '#6A737D',
    'hl_number': '#005CC5',
    'hl_function': '#6F42C1',
    'hl_builtin': '#005CC5',
    'hl_class': '#E36209',
    'hl_decorator': '#6F42C1',
    'hl_self': '#D73A49',
    'hl_type': '#0366D6',
    
    # Line number area
    'line_num_bg': '#FFFFFF',
    'line_num_fg': '#A3AAB1',
    'line_num_current': '#F1F8FF',
    
    # Output Pane
    'output_bg': '#F6F8FA',
    'output_fg': '#24292E',
    'output_border': '#E1E4E8',
    
    # Palette
    'palette_bg': '#FFFFFF',
    'palette_border': '#E1E4E8',
    'palette_input_bg': '#F6F8FA',
    'palette_input_fg': '#24292E',
    'palette_list_bg': '#FFFFFF',
    'palette_list_fg': '#24292E',
    'palette_selected': '#0366D6',
    'palette_selected_fg': '#FFFFFF',
    'sb_handle': '#CDCDCD',
    'sb_handle_hover': '#A6A6A6'
}

def get_current_theme():
    return DARK_THEME if is_dark_mode() else LIGHT_THEME
