import json

def generate_profile_readme(name: str, tech_stack: list[str], current_focus: str) -> str:
    """Generate a high-converting GitHub Profile README."""
    if not name:
        return ""
        
    stack_icons = " | ".join([f"`{tech}`" for tech in tech_stack])
    
    return f"""# Hi there, I'm {name} 👋

## 🚀 About Me
I'm a passionate developer currently focusing on **{current_focus}**. 
I love building tools that automate workflows and solve real problems.

## 💻 Tech Stack
{stack_icons}

## ⚡ Recent Activity
- 🔭 I’m currently working on building AI-powered micro-projects.
- 👯 I’m looking to collaborate on open-source AI tools.
- 📫 How to reach me: Connect with me on LinkedIn!

---
*Created automatically by the AI Profile Generator Tool.*
"""

def save_readme(content: str, filename: str = "GENERATED_README.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    # Test generation
    sample_readme = generate_profile_readme(
        name="Alex The Builder",
        tech_stack=["Python", "React", "Docker", "PostgreSQL"],
        current_focus="Autonomous AI Agents"
    )
    save_readme(sample_readme)
    print("✨ Successfully generated GENERATED_README.md!")
