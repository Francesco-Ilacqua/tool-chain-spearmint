import matplotlib.pyplot as plt
import json
import os

# Default style configuration
DEFAULT_STYLE = {
    "figure.figsize": [16, 9],
    "font.family": "DejaVu Sans",
    "font.size": 18,
    "axes.titlesize": 16,
    "axes.labelsize": 16,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 15
}

CONFIG_FILE = 'matplotlib_config.json'

my_var = 1


def save_style(style_dict=None, path=CONFIG_FILE):
    """
    Save the style dictionary to a JSON file.
    """
    if style_dict is None:
        style_dict = DEFAULT_STYLE
    with open(path, 'w') as f:
        json.dump(style_dict, f, indent=4)


def load_style(path=CONFIG_FILE):
    """
    Load the style from a JSON file or return the default style.
    """
    if os.path.exists(path):
        with open(path, 'r') as f:
            return json.load(f)
    return DEFAULT_STYLE


def apply_style(style_dict=None):
    """
    Apply the given style dictionary to matplotlib.rcParams.
    """
    if style_dict is None:
        style_dict = load_style()
    for key, value in style_dict.items():
        plt.rcParams[key] = value


def get_default_style():
    """
    Return the default style dictionary.
    """
    return DEFAULT_STYLE


# -----------------------------------------------------------
# Preview when run directly
# -----------------------------------------------------------
if __name__ == "__main__":
    import numpy as np

    # Apply the style
    apply_style()

    # Example data
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    # Example plot
    fig, ax = plt.subplots()
    ax.plot(x, y, label='Sine')
    ax.set_title('Preview: Custom Style')
    ax.set_xlabel('X Axis')
    ax.set_ylabel('Y Axis')
    ax.legend()
    plt.tight_layout()
    plt.show()
