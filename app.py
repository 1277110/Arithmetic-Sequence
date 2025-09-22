import streamlit as st
import matplotlib.pyplot as plt

st.title("Arithmetic Sequence Explorer")

# Inputs
a1 = st.number_input("First term (a₁):", value=1)
d = st.number_input("Common difference (d):", value=1)
n = st.number_input("Number of terms (n):", min_value=1, value=10, step=1)

# Generate sequence
sequence = [a1 + i * d for i in range(n)]

st.subheader("Generated Sequence")
st.write(sequence)

# Formula view
st.subheader("General Term Formula")
st.latex(r"a_n = a_1 + (n-1)\,d")

st.write(f"For your values:  aₙ = {a1} + (n-1)({d})")

# Show nth term
an = a1 + (n-1) * d
st.write(f"The {n}th term (aₙ) = **{an}**")

# Sum of n terms
st.subheader("Sum of First n Terms")
st.latex(r"S_n = \\frac{n}{2}(2a_1 + (n-1)d)")

Sn = n * (2*a1 + (n-1)*d) / 2
st.write(f"Sₙ = **{Sn}**")

# Chart
st.subheader("Visualization of the Sequence")
fig, ax = plt.subplots()
ax.plot(range(1, n+1), sequence, marker="o")
ax.set_xlabel("n (term number)")
ax.set_ylabel("aₙ (term value)")
ax.set_title("Arithmetic Sequence")
st.pyplot(fig)
