import streamlit as st


# Function to calculate delivery fee
def calculate_delivery(weight, distance, fragile):
    # Calculate base cost
    base_cost = 5 + (weight * 1) + (distance * 0.5)

    # Add $5 surcharge if distance is over 10 km OR package is fragile
    if distance > 10 or fragile:
        surcharge = 5
    else:
        surcharge = 0

    # Calculate final delivery fee
    final_cost = base_cost + surcharge

    return base_cost, surcharge, final_cost


# Streamlit app title
st.title("Delivery Fee Calculator")

st.write("Calculate the delivery fee for your package.")


# Get customer name
customer_name = st.text_input("Customer Name")


# Get package weight
package_weight = st.number_input(
    "Package Weight (kg)",
    min_value=0.0,
    step=0.1
)


# Get delivery distance
delivery_distance = st.number_input(
    "Delivery Distance (km)",
    min_value=0,
    step=1
)


# Ask if package is fragile
fragile = st.radio(
    "Is the package fragile?",
    ["Yes", "No"]
)


# Calculate button
if st.button("Calculate Delivery Fee"):

    # Check that customer name was entered
    if customer_name == "":
        st.warning("Please enter the customer name.")

    else:
        # Convert Yes/No into True/False
        is_fragile = fragile == "Yes"

        # Calculate delivery fee
        base_cost, surcharge, final_cost = calculate_delivery(
            package_weight,
            delivery_distance,
            is_fragile
        )

        # Display final bill
        st.success("Delivery Bill")

        st.write("Customer Name:", customer_name)
        st.write("Package Weight:", package_weight, "kg")
        st.write("Delivery Distance:", delivery_distance, "km")
        st.write("Fragile:", fragile)

        st.write("Base Cost: $", round(base_cost, 2))
        st.write("Surcharge: $", round(surcharge, 2))

        st.subheader(f"Final Delivery Fee: ${final_cost:.2f}")