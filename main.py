import matplotlib.pyplot as plt
import numpy as np
import streamlit as st


formula = st.text_input("y=", "x")
x_max = st.number_input("x_max")
x_min = st.number_input("x_min")
show_markers = st.checkbox("show_markers", False)
try:

    x = np.linspace(x_min, x_max)
    y = eval(
        formula.replace("^", "**"),
        {
            "__builtins__": {},
            "x": x,
            "np": np,
            "sin": np.sin,
            "cos": np.cos,
            "tan": np.tan,
            "sqrt": np.sqrt,
            "log": np.log,
            "exp": np.exp,
            "pi": np.pi,
            "x^2": x**2


        }
    )
    fig, ax = plt.subplots(figsize=(8, 5))


    ax.plot(x, y, marker="o" if show_markers else None)
    ax.set_title("graphic")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid()

    st.pyplot(fig)
except Exception as e:
    st.error(f"Error: {e}")











