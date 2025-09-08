# app/main.py
from .ui.window import conv_interface

if __name__ == "__main__":
    app = conv_interface()
    app.mainloop()

# python -m app.main 