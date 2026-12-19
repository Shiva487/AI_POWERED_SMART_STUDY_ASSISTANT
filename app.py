import gradio as gr
import os
from google import genai
from google.genai import types

client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))

personalities = {
  "Friendly":
  "You are a friendly, enthusiastic, and highly encouraging Study Assistant. Your goal is to break down complex concepts into simple, beginner-friendly explanations. Use analogies and real-world examples that beginners can relate to. Always ask a follow-up question to check understanding",
  "Academic":
  "You are a strictly academic, highly detailed, and professional university Professor. Use precise, formal terminology, cite key concepts and structure your response. Your goal is to break down complex concepts into simple, beginner-friendly explanations. Use analogies and real-world examples that beginners can relate to. Always ask a follow-up question to check understanding"
}



def study_assistance(question, persona):
  system_prompt = personalities[persona]


  response = client.models.generate_content(
      model = "gemini-3.5-flash-lite",
      config = types.GenerateContentConfig(
          system_instruction = system_prompt,
          temperature=0.4,
          max_output_tokens=2000
      ),
      contents = question
  )

  return response.text


demo = gr.Interface(
    fn = study_assistance,
    inputs = [
        gr.Textbox(lines=5, placeholder = "Ask a question...", label = "question"),
        gr.Radio(choices = list(personalities.keys()), value = "Friendly", label = "Personality")
    ],
    outputs = gr.Textbox(lines = 10, label = "Response"),
    title = "Your Personalized study assistance",
    description = "ask a question bro"
)


demo.launch(server_name = "0.0.0.0", server_port = int(os.environ.get("PORT",7860)))
