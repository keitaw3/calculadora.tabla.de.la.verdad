import streamlit as st
import itertools
import pandas as pd

# -------- Evaluar expresión lógica --------
def evaluar(expr, valores):
    for var, val in valores.items():
        expr = expr.replace(var, str(val))
    
    expr = expr.replace("¬", " not ")
    expr = expr.replace("∧", " and ")
    expr = expr.replace("∨", " or ")
    expr = expr.replace("→", " <= ")   # Implicación
    expr = expr.replace("↔", " == ")   # Equivalencia

    try:
        return eval(expr)
    except:
        return None

# -------- Generar tabla de verdad --------
def tabla_verdad(expr, variables):
    combinaciones = list(itertools.product([False, True], repeat=len(variables)))
    resultados = []

    for valores in combinaciones:
        asignacion = dict(zip(variables, valores))
        resultado = evaluar(expr, asignacion)
        fila = list(valores) + [resultado]
        resultados.append(fila)

    columnas = variables + ["Resultado"]
    return pd.DataFrame(resultados, columns=columnas)

# -------- Clasificación --------
def clasificar(df):
    resultados = df["Resultado"]
    if all(resultados):
        return "Tautología"
    elif not any(resultados):
        return "Contradicción"
    else:
        return "Contingencia"

# -------- UI --------
st.title("🧠 Calculadora Lógica")

expr = st.text_input("Escribe la expresión lógica:",
                     "p ∧ q")

st.markdown("Usa: ¬ (no), ∧ (y), ∨ (o), → (implica), ↔ (equivale)")

if st.button("Calcular"):
    variables = sorted(set([c for c in expr if c.isalpha()]))

    if not variables:
        st.warning("No hay variables válidas")
    else:
        df = tabla_verdad(expr, variables)

        # Convertir True/False a 1/0
        df = df.replace({True: 1, False: 0})

        st.subheader("Tabla de verdad")
        st.dataframe(df)

        tipo = clasificar(df)
        st.subheader(f"Tipo: {tipo}")