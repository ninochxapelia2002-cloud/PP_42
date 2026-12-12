import streamlit as st

st.set_page_config(page_title="პირადი ბიუჯეტის ტრეკერი", page_icon="💰")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.title("პირადი ბიუჯეტის ტრეკერი")
st.caption("ინტერაქტიული აპლიკაცია ყოველდღიური ხარჯების აღრიცხვისთვის")

categories = ["საკვები", "ტრანსპორტი", "სხვა"]

with st.sidebar:
    st.header("ახალი ხარჯის დამატება")
    title = st.text_input("ხარჯის დასახელება", placeholder="მაგ: ყავა, სადილი")
    amount = st.number_input("თანხა", min_value=0.0, step=0.5, format="%.2f")
    category = st.selectbox("კატეგორია", categories)

    if st.button("ხარჯის დამატება", use_container_width=True):
        clean_title = title.strip()
        if not clean_title:
            st.warning("შეიყვანე ხარჯის დასახელება.")
        elif amount <= 0:
            st.warning("შეიყვანე 0-ზე მეტი თანხა.")
        else:
            st.session_state.expenses.append({
                "დასახელება": clean_title,
                "კატეგორია": category,
                "თანხა": float(amount),
            })
            st.success("ხარჯი დაემატა.")

st.divider()

col_filter, col_clear = st.columns([3, 1])

with col_filter:
    filter_option = st.selectbox("ფილტრი კატეგორიით", ["ყველა"] + categories)

with col_clear:
    st.write("")
    st.write("")
    if st.button("სიის გასუფთავება", use_container_width=True):
        st.session_state.expenses = []
        st.rerun()

if filter_option == "ყველა":
    filtered_expenses = st.session_state.expenses
else:
    filtered_expenses = [
        item for item in st.session_state.expenses
        if item["კატეგორია"] == filter_option
    ]

total_amount = sum(item["თანხა"] for item in filtered_expenses)

st.metric("ჯამური ხარჯი", f"{total_amount:.2f}")

if filtered_expenses:
    st.dataframe(filtered_expenses, use_container_width=True, hide_index=True)
else:
    st.info("ამ კატეგორიაში ჩანაწერები ჯერ არ არის.")

    