import streamlit as st
import calculator

def main():
    st.markdown("""
    # 🧮 Simple Calculator
    
    Perform basic arithmetic operations with ease.
    """)

    col1, col2 = st.columns(2)

    with col1:
        num1 = st.number_input("Enter first number", value=0.0, step=1.0)
    
    with col2:
        num2 = st.number_input("Enter second number", value=0.0, step=1.0)

    operation = st.selectbox("Select Operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate", type="primary"):
        try:
            result = 0.0
            if operation == "Add":
                result = calculator.add(num1, num2)
            elif operation == "Subtract":
                result = calculator.subtract(num1, num2)
            elif operation == "Multiply":
                result = calculator.multiply(num1, num2)
            elif operation == "Divide":
                result = calculator.divide(num1, num2)
            
            st.success(f"**Result:** {result}")
        except ValueError as ve:
            st.error(f"Error: {ve}")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
