import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_interview_bot😉")
st.title("AI INTERVIEW BOT")
st.caption("created by: Harish")
role = st.selectbox("job role",
                   ["python developer","java developer","data analyst","full stack developer"])

key=st.secrets("GROQ_API_KEY")
client = Groq(api_key=key)

prompt = "generate 10 interview question for the role of" + role

if st.button("Generate response") :
  response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    message=[
      {
         "role": "system",
         "content": "you are a 10 years experienced technical interviewer"
      },
       {
            "role": "user",
            "content": "prompt"
        }
    ],
    temperature=0.7
   )
  output = response.choices[0].message.content
  st.write(output)
  
