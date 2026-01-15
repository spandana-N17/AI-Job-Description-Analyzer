from transformers import pipeline
import torch

class InsightGenerator:
    def __init__(self, model_name="gpt2"):
        device = 0 if torch.cuda.is_available() else -1
        self.generator = pipeline('text-generation', model=model_name, device=device)

    def generate_insight(self, job_description, skills, experience_level):
        """
        Generates a summary using GPT-2.
        """
        technical_skills = ", ".join(skills['technical_skills'])
        soft_skills = ", ".join(skills['soft_skills'])
        
        prompt = (
            f"Role: {experience_level} position\n"
            f"Technical Skills: {technical_skills}\n"
            f"Soft Skills: {soft_skills}\n"
            f"Job Description: {job_description[:500]}...\n\n"
            f"Summary of work expectations:"
        )

        try:
            results = self.generator(
                prompt, 
                max_length=150, 
                num_return_sequences=1, 
                truncation=True,
                pad_token_id=50256
            )
            insight = results[0]['generated_text'].replace(prompt, "").strip()
            return insight
        except Exception as e:
            return f"Error generating insight: {str(e)}"
