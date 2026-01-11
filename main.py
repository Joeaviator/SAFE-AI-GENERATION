#1. Library Importation
import streamlit as st
import google.generativeai as genai
from PIL import Image #image processing
import re #processing user input
import io #output an image
import config
#2. API Initialize
genai.configure(api_key=config.API_KEY)
#3. Safe Prompt
def safe_prompt(prompt: str)->bool:
    unsafe_keywords=[
        "violence","blood","war","hate","racist","terrorism","nude","nudity","sex","porn","abuse","half-nakedness","explicit"
    ]
    #Check if user input contains these words
    patterns=re.compile("|".join(unsafe_keywords).re.IGNORECASE)
    return not bool(patterns.search(prompt))
#4. Function to Generate Images
def gen_images(prompt: str):
    if not safe_prompt(prompt):
        return None, "👎Cannot be used to generate images..."
    try:
        model=genai.GenerativeModel(
            model_name="models/gemini-2.0-flash-image-generation"
        )
        response_stream=model.generate_content(
            prompt,
            stream=True
        )
        #Combine the Pixels  into one Image
        for chunk in response_stream:
            if hasattr(chunk,"parts"):#check if the generated output is an image
                for part in chunk.parts:
                    if part.inline_data:
                        image_bytes=part.inline_data.data
                        image=Image.open(io.BytesIO(image_bytes))
                        return image,None
        #The image was ot generated
        return None, "❌No Image was generated"
    except Exception as e:
        return None, f"Sorry Error.....{str(e)}"
#5. Main function
def main():
    st.set_page_config(page_title="ImaGENZ", page_icon="📸", layout="centered")
    st.title("ImaGENZ📸")
    st.write("Powered by Gemini and my Brain🔥🔥🔥")
    if "generated_image" not in st.session_state:
        st.session_state.generated_image=None
    with st.form("Image-form"):
        prompt=st.text_area(
            "Describe the image you want generate",
            placeholder="2bestfriends at the beach during sunset.....",
            height=110
        )
        submit=st.form_submit_button("Generate Image")
    if submit:
        if not prompt.strip():
            st.warning("Please enter an Image Description")
    elif not safe_prompt(prompt):
        st.error("Prompt unsafe please try a safe one")
    else:
        with st.spinner("Generating spinner...."):
            image,error=gen_images(prompt)
        if error:
            st.error(error)
        else:
            st.image(image,caption="Generate Image", use_continer_width=True)
            #Add the iage to the session state
            st.session_state.generated_image=image
    #Download button
    if st.session_state.generated_image:
        buffer=io.BytesIO()
        st.session_state.generated_image.save(buffer,format="PNG")
        buffer.seek(0)#Clear the buffer
        st.download_button(
            label="Download Image",
            data=buffer,
            file_name="AI_IMAGE.png",
            mine="image/png"
        )
#6 css/ function call
if __name__=="__main__":
    main()
    



