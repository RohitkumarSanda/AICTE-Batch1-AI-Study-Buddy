import google.generativeai as genai
from dotenv import load_dotenv
import os
import gradio as gr

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def explain_topic(topic):

    if not topic.strip():
        return "Please enter a topic."

    try:
        response = model.generate_content(
            f"""
            Explain {topic} in exactly 5 bullet points.

            Each bullet must be under 40 words.
            Total response under 300 words.
            Simple language only.
            """
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"

def summarize_notes(notes):

    if not notes.strip():
        return "Please paste some notes."

    try:
        response = model.generate_content(
            f"""
            Summarize these notes in SIMPLE bullet points.

            Rules:
            - Maximum 120 words total
            - Use 4-6 bullet points only
            - Keep each bullet short
            - Include only the most important ideas
            - No introduction or conclusion

            Notes:
            {notes}
            """
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"
    

def generate_quiz(topic):

    if not topic.strip():
        return "Please enter a topic."

    try:
        response = model.generate_content(
            f"""
            Create 5 multiple-choice questions on {topic}.

            Format:

            Q1.
            A)
            B)
            C)
            D)

            Answer:

            Repeat for all 5 questions.

            Keep difficulty moderate.
            """
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"
    


with gr.Blocks() as app:

    gr.Markdown("# AI Study Buddy")

    with gr.Tab("Explain Topic"):
        topic_input = gr.Textbox(label="Topic")
        topic_output = gr.Textbox(label="Explanation")
        gr.Button("Explain").click(
            explain_topic,
            inputs=topic_input,
            outputs=topic_output
        )

    with gr.Tab("Summarize Notes"):
        notes_input = gr.Textbox(
            label="Paste Notes",
            lines=10
        )
        notes_output = gr.Textbox(label="Summary")
        gr.Button("Summarize").click(
            summarize_notes,
            inputs=notes_input,
            outputs=notes_output
        )

    with gr.Tab("Generate Quiz"):
        quiz_input = gr.Textbox(label="Topic")
        quiz_output = gr.Textbox(label="Quiz")
        gr.Button("Generate Quiz").click(
            generate_quiz,
            inputs=quiz_input,
            outputs=quiz_output
        )
        gr.Markdown(
    "Developed using Python, Gemini API and Gradio"
)



app.launch()


