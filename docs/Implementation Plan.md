Ojas AI

🗂 Modular Implementation Plan (One Feature per Day)
Phase 1 – Core Chatbot (Text Only)

Goal: Have a minimal working chatbot with empathetic responses.

Day 1:

Set up project repo (GitHub/GitLab).

Initialize Python environment (requirements.txt: transformers, gradio).

Create a basic Gradio chatbot UI with static responses (no ML yet).

Day 2:

Integrate DialoGPT-small for response generation.

Wrap inside Gradio chat interface.

Test conversation flow with text input/output.

Day 3:

Add DistilBERT sentiment classifier.

Show sentiment tag (positive/negative/neutral) alongside each user input.

Keep it simple: print sentiment in console/log.

Day 4:

Build empathetic wrapper:

Prepend DialoGPT responses with empathetic templates (e.g., “I hear you, that must feel tough. …”).

Finalize Phase 1 MVP: Text-only chatbot with basic empathy + sentiment detection.

Phase 2 – Voice Integration

Goal: Add speech input and output so users can “talk” to the bot.

Day 5:

Integrate Whisper-small (speech-to-text).

Add mic input button in Gradio.

Convert voice → text → chatbot → text response.

Day 6:

Add Coqui TTS for text-to-speech.

Convert chatbot’s response into audio and play in UI.

Now users can talk and listen.

Phase 3 – Guided Exercises

Goal: Add mindfulness features beyond chat.

Day 7:

Collect 2–3 free MP3s (breathing, meditation, grounding exercises).

Store in assets/ folder.

Day 8:

Add trigger logic:

If negative sentiment detected 3+ times in a row, prompt user with:

“I noticed you might be feeling low. Would you like to try a quick exercise?”

Button: “Start Exercise” → plays MP3.

Day 9:

Expand guided exercises: add choice menu (Breathing / Meditation / Body Scan).

UI: clean buttons inside Gradio for selection.

Phase 4 – Sentiment Trends Dashboard

Goal: Track mood/emotion history + visualize insights.

Day 10:

Store each user input + sentiment score into CSV (logs/sentiment_log.csv).

Structure: timestamp | user_input | sentiment | bot_response.

Day 11:

Set up Streamlit app reading CSV.

Show daily average sentiment score in a simple line chart.

Day 12:

Expand dashboard:

Pie chart of emotion distribution (joy/sadness/etc. from GoEmotions).

Word cloud of most frequent user expressions (optional, still free).

Phase 5 – Polish & Uniqueness

Goal: Make it visually soothing + personal.

Day 13:

Add custom avatar for the companion (AI-generated art or minimal illustration).

Place it in chatbot UI.

Day 14:

Apply color scheme (calm blues/greens/pastel).

Refine UI layout for both Gradio (chat) + Streamlit (dashboard).

Day 15:

Add branding (finalize companion’s name, e.g., Chetas or Mitraya).

Update readme with story: “Your AI-powered empathetic mental health companion.”

Phase 6 – Optional Future Add-ons

(Add once MVP is polished)

Day 16+:

Journaling Mode → text box for reflections, stored separately.

Daily Check-in Prompts → timed message (“What’s one good thing that happened today?”).

Offline App Packaging → bundle with PyInstaller / Electron.

🔑 Key Notes

Each phase is self-contained → working product after every 3–4 days.

You can demo each stage on Hugging Face Spaces (chat) and Streamlit Cloud (dashboard).

After Phase 5, you’ll already have a portfolio-ready product.