import streamlit as st
from validator import validate
st.title('DFA Software Requirement Validator')
text=st.text_area('Requirement','The system shall generate reports.')
if st.button('Validate'):
    r=validate(text)
    (st.success if r['accepted'] else st.error)('Accepted' if r['accepted'] else 'Rejected')
    st.write('Tokens:', ' '.join(r['tokens']))
    st.write('State trace:', ' → '.join(r['trace']))
    if r['error']: st.write(r['error'])
