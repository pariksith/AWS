from transformers import pipeline

# Use distilgpt2 for story generation
generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

def generate_story(prompt: str, length: int = 250):
    """
    Generates a creative short story based on user input with improved prompt following.
    """
    if not prompt.strip():
        return "⚠️ Please enter a story prompt."
    
    # Enhanced prompt engineering for better adherence
    full_prompt = (
        f"Story prompt: {prompt}\n\n"
        f"Story: Once upon a time, related to {prompt}, "
    )
    
    try:
        output = generator(
            full_prompt,
            max_length=length,
            temperature=0.85,  # Slightly lower for more coherent output
            top_p=0.92,
            top_k=50,
            repetition_penalty=1.2,  # Higher penalty to reduce repetition
            num_return_sequences=1,
            do_sample=True,
            pad_token_id=generator.tokenizer.eos_token_id
        )
        
        story = output[0]["generated_text"]
        
        # Remove the prompt prefix
        if "Story: " in story:
            story = story.split("Story: ", 1)[1]
        story = story.replace(full_prompt, "").strip()
        
        # Clean up the story
        sentences = []
        for sentence in story.split("."):
            sentence = sentence.strip()
            # Filter out very short or repetitive sentences
            if len(sentence) > 15 and sentence not in sentences:
                sentences.append(sentence)
            if len(sentences) >= 10:  # Limit to reasonable number of sentences
                break
        
        final_story = ". ".join(sentences)
        if final_story and not final_story.endswith("."):
            final_story += "."
            
        return final_story if final_story else "Story generation failed. Please try a different prompt."
        
    except Exception as e:
        return f"❌ Error generating story: {str(e)}"
