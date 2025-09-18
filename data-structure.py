# from pydantic import BaseModel
# from config import*

# # Define your data structure
# class PersonInfo(BaseModel):
#     name: str
#     age: int
#     occupation: str

# # Create agent with structured output
# agent = Agent(
#     name="InfoCollector",
#     instructions="Provide the user info",
#     output_type=PersonInfo,
#     model=model
# )

# # Test it
# result = Runner.run_sync(
#     agent, 
#     "Hi, I'm Alice, I'm 25 years old and I work as a teacher."
# )

# # Now you get perfect structured data!
# print("Type:", type(result.final_output))        # <class 'PersonInfo'>
# print("Name:", result.final_output.name)         # "Alice"
# print("Age:", result.final_output.age)           # 25
# print("Job:", result.final_output.occupation)    # "teacher"



# #-------------Different Data Types-------------------

# from typing import Optional, List
# from datetime import datetime
# from pydantic import BaseModel
# from config import*


# class ProductInfo(BaseModel):
#     name: str                           # Text
#     price: str                        # Decimal number
#     in_stock: bool                      # True/False
#     categories: List[str]               # List of text items
#     discount_percent: Optional[str] = 0 # Optional number, default 0
#     reviews_count: int                  # Whole number

# # Create product info extractor
# agent = Agent(
#     name="ProductExtractor",
#     instructions="Extract product information from product descriptions.",
#     output_type=ProductInfo,
#     model=model
# )

# # Test with product description
# result = Runner.run_sync(
#     agent,
#     "The iPhone 15 Pro costs $999.99, with '10%' discount it's available in electronics and smartphones categories, currently in stock with 1,247 reviews."
# )

# print("Product:", result.final_output.name)         # "iPhone 15 Pro"
# print("Price:", result.final_output.price)          # 999.99
# print("In Stock:", result.final_output.in_stock)    # True
# print("Categories:", result.final_output.categories) # ["electronics", "smartphones"]
# print("Discount:", result.final_output.discount_percent) # 1247
# print("Reviews:", result.final_output.reviews_count) # 1247




# #-------------------------Real World Application----------------------------

# from datetime import datetime
# from typing import List, Optional
# from pydantic import BaseModel
# from config import*

# class ActionItem(BaseModel):
#     task: str
#     assignee: str
#     due_date: Optional[str] = None
#     priority: str = "medium"

# class Decision(BaseModel):
#     topic: str
#     decision: str
#     rationale: Optional[str] = None

# class MeetingMinutes(BaseModel):
#     meeting_title: str
#     date: str
#     attendees: List[str]
#     agenda_items: List[str]
#     key_decisions: List[Decision]
#     action_items: List[ActionItem]
#     next_meeting_date: Optional[str] = None
#     meeting_duration_minutes: int

# # Meeting minutes extractor
# agent = Agent(
#     name="MeetingSecretary",
#     instructions="""Extract structured meeting minutes from meeting transcripts.
#     Identify all key decisions, action items, and important details""",
#     output_type=MeetingMinutes,
# )

# meeting_transcript = """
# Marketing Strategy Meeting - January 15, 2024
# Attendees: Sarah (Marketing Manager), John (Product Manager), Lisa (Designer), Mike (Developer)
# Duration: 90 minutes

# Agenda:
# 1. Q1 Campaign Review
# 2. New Product Launch Strategy  
# 3. Budget Allocation
# 4. Social Media Strategy

# Key Decisions:
# - Approved $50K budget for Q1 digital campaigns based on strong ROI data
# - Decided to launch new product in March instead of February for better market timing
# - Will focus social media efforts on Instagram and TikTok for younger demographics

# Action Items:
# - Sarah to create campaign timeline by January 20th (high priority)
# - John to finalize product features by January 25th
# - Lisa to design landing page mockups by January 22nd
# - Mike to review technical requirements by January 30th

# Next meeting: January 29, 2024
# """

# result = Runner.run_sync(agent, meeting_transcript)

# print("=== Meeting Minutes ===")
# print(f"Meeting Minutes: {result.final_output}")


#----------Recipe Analyzer----------------


from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
from config import*

class Ingredient(BaseModel):
    name: str
    amount: str
    unit: str
    notes: Optional[str] = None

class NutritionInfo(BaseModel):
    calories_per_serving: Optional[int] = None
    prep_time_minutes: int
    cook_time_minutes: int
    difficulty_level: str = Field(..., pattern=r'^(easy|medium|hard)$')
    

    @field_validator("difficulty_level", mode="before")
    def lowercase_difficulty(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v

class Recipe(BaseModel):
    title: str
    description: str
    servings: int
    ingredients: List[Ingredient]
    instructions: List[str]
    nutrition: NutritionInfo
    cuisine_type: str
    dietary_tags: List[str]  # vegetarian, vegan, gluten-free, etc.

# Create recipe analyzer
recipe_analyzer = Agent(
    name="RecipeAnalyzer",
    instructions="Extract detailed recipe information from recipe text.",
    output_type=Recipe,
    model=model
)

# Test with recipe
recipe_text = """
Spaghetti Carbonara
A classic Italian pasta dish with eggs, cheese, and pancetta.
Serves 4 people. Prep time: 15 minutes, Cook time: 20 minutes. Medium difficulty.

Ingredients:
- 400g spaghetti pasta
- 150g pancetta, diced
- 3 large eggs
- 100g Parmesan cheese, grated
- 2 cloves garlic, minced
- Black pepper to taste
- Salt for pasta water

Instructions:
1. Boil salted water and cook spaghetti according to package directions
2. Fry pancetta in a large pan until crispy
3. Beat eggs with Parmesan cheese in a bowl
4. Drain pasta and add to pancetta pan
5. Remove from heat and quickly mix in egg mixture
6. Serve immediately with extra Parmesan

Cuisine: Italian
Dietary notes: Contains gluten, dairy, and eggs
Approximate calories: 650 per serving
"""

result = Runner.run_sync(recipe_analyzer, recipe_text)

print("=== Recipe Analysis ===")
print(f"Title: {result.final_output.title}")
print(f"Description: {result.final_output.description}")
print(f"Servings: {result.final_output.servings}")
print(f"Cuisine: {result.final_output.cuisine_type}")
print(f"Difficulty: {result.final_output.nutrition.difficulty_level}")
print(f"Total Time: {result.final_output.nutrition.prep_time_minutes + result.final_output.nutrition.cook_time_minutes} minutes")

print("\nIngredients:")
for ing in result.final_output.ingredients:
    notes_str = f" ({ing.notes})" if ing.notes else ""
    print(f"  • {ing.amount} {ing.unit} {ing.name}{notes_str}")

print("\nInstructions:")
for i, step in enumerate(result.final_output.instructions, 1):
    print(f"  {i}. {step}")

print(f"\nDietary Tags: {', '.join(result.final_output.dietary_tags)}")
if result.final_output.nutrition.calories_per_serving:
    print(f"Calories per serving: {result.final_output.nutrition.calories_per_serving}")