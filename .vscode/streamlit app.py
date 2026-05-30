from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from google import genai
import uvicorn
import markdown

# ==================================================
# GEMINI CONFIGURATION
# ==================================================
# 🔴 Replace with your real API key
client = genai.Client(api_key="AIzaSyDixMX93R10oTz5fl5Fjq86ggkmezI9l0E")

app = FastAPI()

# ==================================================
# AI CURRICULUM GENERATION
# ==================================================
def generate_curriculum(course, duration, level):
    try:
        prompt = f"""
Create a clean, professional academic curriculum using proper markdown formatting.

Structure the curriculum as:
# Course TitleS
## Course Overview
## Program Objectives
## Module-wise Curriculum
## Learning Outcomes
## Academic Optimization

Use bullet points and clear headings.

Course Name: {course}
Duration: {duration}
Level: {level}
"""

        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        # Convert Markdown to HTML
        html_content = markdown.markdown(response.text)

        return html_content

    except Exception as e:
        return f"<p style='color:red;'>AI Error: {e}</p>"


# ==================================================
# INPUT PAGE (PROFESSIONAL FORM)
# ==================================================
@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>AI Curriculum Design System</title>
<style>
body {
    font-family: 'Inter', 'Segoe UI', Arial, sans-serif;
    background: #f5f7fb;
    margin: 0;
}
.container {
    max-width: 850px;
    margin: 70px auto;
    background: white;
    padding: 45px;
    border-radius: 16px;
    box-shadow: 0 15px 35px rgba(0,0,0,0.07);
}
h2 {
    text-align: center;
    color: #111827;
    margin-bottom: 30px;
}
.grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 22px;
}
.full {
    grid-column: span 2;
}
label {
    font-size: 14px;
    font-weight: 600;
    color: #374151;
}
input, select {
    width: 100%;
    padding: 14px;
    margin-top: 6px;
    border-radius: 10px;
    border: 1px solid #d1d5db;
    font-size: 15px;
}
button {
    width: 100%;
    padding: 16px;
    margin-top: 32px;
    border-radius: 12px;
    border: none;
    font-size: 16px;
    font-weight: 600;
    background: linear-gradient(90deg, #2563eb, #1e40af);
    color: white;
    cursor: pointer;
}
button:hover {
    opacity: 0.9;
}
</style>
</head>
<body>

<div class="container">
    <h2>AI Curriculum Design System</h2>

    <form method="post" action="/generate">
        <div class="grid">

            <div class="full">
                <label>Course Name</label>
                <input name="course" placeholder="e.g. Machine Learning" required>
            </div>

            <div>
                <label>Duration</label>
                <select name="duration" required>
                    <option>3 Months</option>
                    <option>6 Months</option>
                    <option>1 Year</option>
                    <option>2 Years</option>
                </select>
            </div>

            <div>
                <label>Level</label>
                <select name="level" required>
                    <option>Beginner</option>
                    <option>Intermediate</option>
                    <option>Advanced</option>
                </select>
            </div>

        </div>

        <button type="submit">Generate Curriculum</button>
    </form>
</div>

</body>
</html>
"""


# ==================================================
# OUTPUT PAGE (PROFESSIONAL WEBSITE UI)
# ==================================================
@app.post("/generate", response_class=HTMLResponse)
def generate(course: str = Form(...),
             duration: str = Form(...),
             level: str = Form(...)):

    content = generate_curriculum(course, duration, level)

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>Generated Curriculum</title>
<style>
body {{
    font-family: 'Inter', 'Segoe UI', Arial, sans-serif;
    background: #f3f4f6;
    margin: 0;
}}
.wrapper {{
    max-width: 1100px;
    margin: 50px auto;
}}
.header {{
    background: linear-gradient(90deg, #2563eb, #1e3a8a);
    color: white;
    padding: 40px;
    border-radius: 16px 16px 0 0;
}}
.header h1 {{
    margin: 0;
    font-size: 26px;
}}
.badges {{
    margin-top: 14px;
}}
.badge {{
    display: inline-block;
    background: rgba(255,255,255,0.2);
    padding: 6px 14px;
    border-radius: 20px;
    margin-right: 8px;
    font-size: 13px;
}}
.content {{
    background: white;
    padding: 50px;
    border-radius: 0 0 16px 16px;
    box-shadow: 0 15px 35px rgba(0,0,0,0.08);
}}
.content h1 {{
    font-size: 24px;
}}
.content h2 {{
    color: #2563eb;
    margin-top: 35px;
    font-size: 20px;
}}
.content h3 {{
    color: #1e40af;
    margin-top: 25px;
}}
.content ul {{
    margin-left: 22px;
    line-height: 1.8;
}}
.content p {{
    line-height: 1.8;
    color: #374151;
}}
.back {{
    display: inline-block;
    margin-top: 40px;
    padding: 12px 28px;
    border-radius: 10px;
    background: #2563eb;
    color: white;
    text-decoration: none;
    font-weight: 600;
}}
</style>
</head>
<body>

<div class="wrapper">

    <div class="header">
        <h1>AI Generated Curriculum</h1>
        <div class="badges">
            <span class="badge">{course}</span>
            <span class="badge">{duration}</span>
            <span class="badge">{level}</span>
        </div>
    </div>

    <div class="content">
        {content}
        <a class="back" href="/">Generate Another Curriculum</a>
    </div>

</div>

</body>
</html>
"""


# ==================================================
# RUN SERVER
# ==================================================
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)