import streamlit as st
import datetime

with st.form('food_form'):
    st.title('Food Ordering App',text_alignment="center")

    c1,c2 = st.columns(2)
    first_name = c1.text_input('First Name :',placeholder = 'XYZ')
    last_name = c2.text_input('Last Name :',placeholder = 'Mistry')

    city = st.selectbox('Select your city :', ['Ahmedabad', 'Surat', 'Vadodara', 'Vasad', 'Bhavnagar', 'Gandhinagar', 'Rajkot'])

    food_preference = st.multiselect('Select your food preference :', ['Gujarati', 'Punjabi', 'South-Indian', 'Rajasthani', 'Bengali', 'Maharashtrian'])

    how_many_people_for_order_from_restaurant = st.slider('How many people for ordered food from restaurant :', 0, 50, 0)

    gender = st.radio('Select your gender', ['Male', 'Female', 'Other'])

    dob = st.date_input('Select your date of birth :', datetime.date(2000, 1, 1))

    audio = st.audio_input('Upload your audio :')
    if audio:
        st.write('Message recorded successfully')
        st.audio(audio)

    feedback = st.text_area("Enter Your Feedback")

    check = st.checkbox('I agree to your Terms and Conditions')
    
    submit = st.form_submit_button('Submit', type='primary', use_container_width=True)

    if submit:
        if first_name == '' or last_name == '':
            st.error('Please enter your Full Name.')
        elif check == False:
            st.error('Please agree to Our Terms and Conditions.')
        else:
            st.balloons()
            st.success("Your Ordered Successful")
            st.write('Name : ', first_name, last_name)
            st.write('City :', city)
            st.write('Food Preference :',', '.join(food_preference))
            st.write('Total People for Orders :', how_many_people_for_order_from_restaurant)
            st.write('Gender :', gender)
            st.write('Date of Birth :', dob)
            st.write('Feedback :', feedback)