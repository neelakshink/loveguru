import gradio as gr
import google.generativeai as genai


def loveguru_llm(myprompt):
    """
    Function to get romantic advice from Gemini AI
    """
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        chat = model.start_chat(history=[
            {"role": "user", "parts": ["You are a love guru. Reply in romantic poetic paragraphs and give heartfelt advice."]}
        ])
        response = chat.send_message(myprompt)
        return response.text
    except Exception as e:
        return f"Sorry, I couldn't connect to the AI service. Error: {str(e)}"

def get_love_advice(text):
    """
    Main function that processes user input and provides love advice
    """
    if not text:
        return "<p style='color:gray; font-size:16px;'>Please enter some text to get started! 💕</p>"
    
   
    ai_advice = ""
    
    lower_text = text.lower()
    
    
    base_response = f"<div style='background-color:#f0f8ff; padding:15px; border-radius:10px; margin:10px 0;'>"
    base_response += f"<p style='color:#333; font-weight:bold; font-size:18px;'>💌 Your Message: {text}</p>"
    base_response += "</div>"
    
    
    advice_html = "<div style='background-color:#fff0f5; padding:15px; border-radius:10px; margin:10px 0;'>"
    
    if any(word in lower_text for word in ['love', 'heart', 'romance', 'feelings']):
        advice = "💖 Love is the most beautiful emotion! Remember that true love starts with loving yourself first. When you radiate self-love, you attract genuine connections."
        color = "purple"
    elif any(word in lower_text for word in ['relationship', 'partner', 'dating', 'together']):
        advice = "💑 Healthy relationships are built on trust, communication, and respect! Remember to be yourself and communicate openly with your partner."
        color = "blue"
    elif any(word in lower_text for word in ['sad', 'hurt', 'breakup', 'heartbreak', 'pain', 'lonely']):
        advice = "🌟 Every ending is a new beginning. Heartbreak is painful, but it teaches us about our capacity to love. You are stronger and more resilient than you think!"
        color = "orange"
    elif any(word in lower_text for word in ['crush', 'like', 'attraction', 'interested']):
        advice = "😊 Having a crush is exciting! Take your time to get to know them. Authentic connections happen when you're genuinely yourself."
        color = "pink"
    elif any(word in lower_text for word in ['marriage', 'wedding', 'proposal', 'forever']):
        advice = "💍 Marriage is a beautiful commitment! It's about growing together, supporting each other, and choosing love every day."
        color = "gold"
    else:
        advice = "✨ Love comes in many forms - romantic love, friendship, family love, and self-love. Embrace all the love in your life and spread kindness wherever you go!"
        color = "green"
    
    advice_html += f"<p style='color:{color}; font-style:italic; font-size:16px; line-height:1.6;'>{advice}</p>"
    advice_html += "</div>"
    
    
    ai_section = ""
    if ai_advice:
        ai_section = f"""
        <div style='background-color:#f5f5dc; padding:15px; border-radius:10px; margin:10px 0; border-left:4px solid #ff69b4;'>
            <h3 style='color:#ff69b4; margin-top:0;'>🌹 AI Love Guru Says:</h3>
            <p style='color:#333; font-size:16px; line-height:1.6; font-style:italic;'>{ai_advice}</p>
        </div>
        """
    
    return base_response + advice_html + ai_section


def create_interface():
    """
    Create and configure the Gradio interface
    """
    
    input_textbox = gr.Textbox(
        label="💕 Share your thoughts about love",
        placeholder="Tell me about your love life, relationships, or ask for advice...",
        lines=3,
        max_lines=5
    )
    
    output_html = gr.HTML(label="💖 Love Guru's Advice")
    
   
    interface = gr.Interface(
        fn=get_love_advice,
        inputs=[input_textbox],
        outputs=output_html,
        title="💝 Love Guru - Your Personal Love Advisor",
        description="""
        <div style='text-align:center; padding:20px;'>
            <h3>Welcome to the Love Guru! 💕</h3>
            <p>Share your thoughts about love, relationships, or ask for advice. 
            I'm here to provide heartfelt guidance and romantic wisdom!</p>
        </div>
        """,
        theme=gr.themes.Soft(),
        examples=[
            ["I'm feeling lonely and want to find love"],
            ["How do I know if someone likes me back?"],
            ["I'm going through a difficult breakup"],
            ["What makes a relationship last?"],
            ["I want to propose to my partner"]
        ]
    )
    
    return interface


if __name__ == "__main__":
    # Create the interface
    iface = create_interface()
    
    # Launch the application
    iface.launch(
        share=False,         
        debug=True,          
        
    )

