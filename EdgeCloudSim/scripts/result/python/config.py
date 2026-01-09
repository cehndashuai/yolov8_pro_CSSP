def get_configuration():
    """
    Returns a dictionary containing all simulation and plotting parameters.
    Equivalent to getConfiguration.m.
    """
    config = {
        # 🔥 关键修改1：改为你仿真结果的绝对路径（必改！）
        'folder_path': '/root/autodl-tmp/EdgeCloudSim/scripts/tutorial1/output/05-01-2026_10-24/default_config',
        'num_iterations': 10,
        
        'x_tick_interval': 1,
        'scenario_types': ['RANDOM_FIT', 'WORST_FIT', 'BEST_FIT', 'FIRST_FIT', 'NEXT_FIT'],
        'legends': ['RND', 'WF', 'BF', 'FF', 'NF'],
        'figure_position': [6, 3, 15, 15],  # [left, bottom, width, height] in centimeters
        'font_sizes': [13, 12, 12],  # [xy_label, legend, xy_axis_ticks]
        'x_axis_label': 'Number of Clients',
        
        'min_devices': 200,
        'step_devices': 100,  
        'max_devices': 300,   
        
        'use_scientific_notation_x_axis': False,
        'save_figure_as_pdf': True,
        'plot_confidence_interval': True,
        'use_color': True,
        # Colors for plots
        'colors': [
            [0.55, 0, 0],       # Color for first line (RANDOM_FIT)
            [0, 0.15, 0.6],     # Color for second line (WORST_FIT)
            [0, 0.23, 0],       # Color for third line (BEST_FIT)
            [0.6, 0, 0.6],      # Color for fourth line (FIRST_FIT)
            [0.08, 0.08, 0.08]  # Color for fifth line (NEXT_FIT)
        ],
        # Line styles and markers for colorless plots
        'bw_markers': ['-k*', '-ko', '-ks', '-kv', '-kp'],
        # Line styles and markers for colorful plots
        'color_markers': ['-*', '-o', '-s', '-v', '-p']
    }
    return config