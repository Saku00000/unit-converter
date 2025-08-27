import streamlit as st

# --------------------
# Conversion factors
# --------------------
LENGTH_FACTORS = {
    "meter (m)": 1.0,
    "kilometer (km)": 1000.0,
    "centimeter (cm)": 0.01,
    "millimeter (mm)": 0.001,
    "inch (in)": 0.0254,
    "foot (ft)": 0.3048,
    "yard (yd)": 0.9144,
    "mile (mi)": 1609.344,
}

MASS_FACTORS = {
    "kilogram (kg)": 1.0,
    "gram (g)": 0.001,
    "milligram (mg)": 1e-6,
    "pound (lb)": 0.45359237,
    "ounce (oz)": 0.028349523125,
    "tonne (t)": 1000.0,
}

VOLUME_FACTORS = {
    "liter (L)": 1.0,
    "milliliter (mL)": 0.001,
    "cubic meter (m³)": 1000.0,
    "US gallon (gal)": 3.785411784,
    "US quart (qt)": 0.946352946,
    "US pint (pt)": 0.473176473,
}

SPEED_FACTORS = {
    "meter/second (m/s)": 1.0,
    "kilometer/hour (km/h)": 0.27777777777778,
    "mile/hour (mph)": 0.44704,
    "knot (kn)": 0.514444,
}

TEMPERATURE_UNITS = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]

CATEGORIES = {
    "Length": LENGTH_FACTORS,
    "Mass": MASS_FACTORS,
    "Volume": VOLUME_FACTORS,
    "Speed": SPEED_FACTORS,
    "Temperature": TEMPERATURE_UNITS,
}

# --------------------
# Conversion logic
# --------------------
def convert_temperature(src, dst, x):
    if src == dst:
        return x
    if src == "Celsius (°C)" and dst == "Fahrenheit (°F)":
        return x * 9/5 + 32
    if src == "Fahrenheit (°F)" and dst == "Celsius (°C)":
        return (x - 32) * 5/9
    if src == "Celsius (°C)" and dst == "Kelvin (K)":
        return x + 273.15
    if src == "Kelvin (K)" and dst == "Celsius (°C)":
        return x - 273.15
    if src == "Fahrenheit (°F)" and dst == "Kelvin (K)":
        return (x - 32) * 5/9 + 273.15
    if src == "Kelvin (K)" and dst == "Fahrenheit (°F)":
        return (x - 273.15) * 9/5 + 32
    return x

def convert_value(category, from_unit, to_unit, value):
    try:
        x = float(value)
    except:
        return "Enter a valid number"
    
    if category == "Temperature":
        return round(convert_temperature(from_unit, to_unit, x), 6)
    
    factors = CATEGORIES[category]
    return round(x * factors[from_unit] / factors[to_unit], 6)

# --------------------
# Streamlit UI
# --------------------
st.title("🧮 Simple Unit Converter")

category = st.selectbox("Category", list(CATEGORIES.keys()))

if category == "Temperature":
    from_unit = st.selectbox("From", TEMPERATURE_UNITS)
    to_unit = st.selectbox("To", TEMPERATURE_UNITS, index=1)
else:
    from_unit = st.selectbox("From", list(CATEGORIES[category].keys()))
    to_unit = st.selectbox("To", list(CATEGORIES[category].keys()), index=1)

value = st.number_input("Enter value", value=1.0)

if st.button("Convert"):
    result = convert_value(category, from_unit, to_unit, value)
    st.success(f"Result: {result} {to_unit}")
