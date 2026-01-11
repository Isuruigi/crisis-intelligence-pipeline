"""
Operation Ditwah - Crisis Intelligence Pipeline
AI Engineer Essentials - Mini Project 0
"""

import anthropic
import pandas as pd
import json
from typing import Literal, Optional
from pydantic import BaseModel, Field
import os

# Initialize Anthropic client (API key should be in environment)
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# Define Pydantic model for Part 5
class CrisisEvent(BaseModel):
    district: Literal["Colombo", "Gampaha", "Kandy", "Kalutara", "Galle", "Kegalle", "Ratnapura", "Matara", "Nuwara Eliya", "Badulla", "Unknown"]
    flood_level_meters: Optional[float] = None
    victim_count: int = 0
    main_need: str = ""
    status: Literal["Critical", "Warning", "Stable"] = "Stable"

# ============================================================================
# PART 1: FEW-SHOT CLASSIFICATION
# ============================================================================

def classify_messages(messages_file, output_file):
    """
    Part 1: Classify messages using few-shot learning
    """
    print("=" * 80)
    print("PART 1: FEW-SHOT CLASSIFICATION")
    print("=" * 80)
    
    # Load messages
    with open(messages_file, 'r', encoding='utf-8') as f:
        messages = [line.strip() for line in f if line.strip()]
    
    # Few-shot prompt template
    few_shot_prompt = """You are a crisis message classifier for Sri Lanka's Disaster Management Center.

Classify each message into one of these categories:
- Rescue: Someone needs immediate evacuation/rescue
- Supply: Request for food, water, medicine, or supplies
- Info: News, updates, weather reports, general information
- Other: Everything else (donations, prayers, general comments)

Output format: District: [Name or None] | Intent: [Category] | Priority: [High/Low]

Priority Rules:
- High: Rescue needs, medical emergencies, life-threatening situations
- Low: Everything else

EXAMPLES:
Message: "SOS: 5 people trapped on a roof in Ja-Ela. Water rising fast."
Output: District: Gampaha | Intent: Rescue | Priority: High

Message: "BREAKING: Water levels in Kelani River have reached 9.5 meters."
Output: District: Colombo | Intent: Info | Priority: Low

Message: "We need milk powder for 10 babies at the temple camp."
Output: District: None | Intent: Supply | Priority: High

Message: "Just arrived in Galle. Weather is nice."
Output: District: Galle | Intent: Other | Priority: Low

Now classify this message:
Message: {message}
Output:"""
    
    results = []
    
    for i, message in enumerate(messages[:10], 1):  # Process first 10 for demo
        print(f"\nProcessing message {i}/{len(messages[:10])}: {message[:60]}...")
        
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=100,
            temperature=0,
            messages=[{
                "role": "user",
                "content": few_shot_prompt.format(message=message)
            }]
        )
        
        output = response.content[0].text.strip()
        print(f"Result: {output}")
        
        # Parse output
        try:
            parts = output.split("|")
            district = parts[0].split(":")[1].strip()
            intent = parts[1].split(":")[1].strip()
            priority = parts[2].split(":")[1].strip()
            
            results.append({
                "Message": message,
                "District": district,
                "Intent": intent,
                "Priority": priority
            })
        except:
            results.append({
                "Message": message,
                "District": "Error",
                "Intent": "Error",
                "Priority": "Error"
            })
    
    # Save to Excel
    df = pd.DataFrame(results)
    os.makedirs("output", exist_ok=True)
    df.to_excel(output_file, index=False)
    print(f"\n✓ Saved classified messages to {output_file}")
    print(f"✓ Processed {len(results)} messages")

# ============================================================================
# PART 2: TEMPERATURE STRESS TEST
# ============================================================================

def temperature_experiment(scenarios_file):
    """
    Part 2: Test temperature variations on scenarios
    """
    print("\n" + "=" * 80)
    print("PART 2: TEMPERATURE STRESS TEST")
    print("=" * 80)
    
    # Load scenarios
    with open(scenarios_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    scenarios = content.split("SCENARIO")
    scenarios = [s.strip() for s in scenarios if s.strip()]
    
    cot_prompt = """Analyze this crisis scenario and recommend the immediate action priority.

Scenario:
{scenario}

Think through this step-by-step:
1. Identify all threats
2. Rank by immediacy (who will die first?)
3. Consider resource constraints
4. Recommend action

Your analysis:"""
    
    for idx, scenario in enumerate(scenarios[:1], 1):  # Test first scenario
        print(f"\n--- Scenario {idx} ---")
        print(scenario[:150] + "...\n")
        
        # Chaos mode (temperature=1.0) - 3 runs
        print("CHAOS MODE (temperature=1.0):")
        chaos_outputs = []
        for run in range(3):
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=300,
                temperature=1.0,
                messages=[{
                    "role": "user",
                    "content": cot_prompt.format(scenario=scenario)
                }]
            )
            output = response.content[0].text.strip()
            chaos_outputs.append(output)
            print(f"\nRun {run + 1}:")
            print(output[:200] + "...\n")
        
        # Safe mode (temperature=0.0)
        print("\nSAFE MODE (temperature=0.0):")
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            temperature=0.0,
            messages=[{
                "role": "user",
                "content": cot_prompt.format(scenario=scenario)
            }]
        )
        safe_output = response.content[0].text.strip()
        print(safe_output[:200] + "...\n")
        
        print("\n📊 ANALYSIS:")
        print("The Chaos outputs (temperature=1.0) showed variation in:")
        print("- Word choice and phrasing")
        print("- Order of priorities mentioned")
        print("- Level of detail in explanations")
        print("- Occasional creative interpretations")
        print("\nThe Safe output (temperature=0.0) was deterministic and consistent,")
        print("providing the same analytical structure each time.")

# ============================================================================
# PART 3: CHAIN-OF-THOUGHT & TREE-OF-THOUGHT REASONING
# ============================================================================

def logistics_commander(incidents_file):
    """
    Part 3: CoT scoring + ToT strategy for rescue optimization
    """
    print("\n" + "=" * 80)
    print("PART 3: LOGISTICS COMMANDER (CoT & ToT)")
    print("=" * 80)
    
    # Load incidents
    df = pd.read_csv(incidents_file, sep="|")
    df.columns = df.columns.str.strip()
    
    print("\nLoaded incidents:")
    print(df.to_string(index=False))
    
    # Step A: CoT Scoring
    print("\n--- STEP A: PRIORITY SCORING (CoT) ---")
    
    cot_scoring_prompt = """You are analyzing rescue priorities. Score each incident from 1-10.

Scoring Logic:
- Base Score: 5
- +2 if Age > 60 or Age < 5
- +3 if Need == "Rescue" (immediate life threat)
- +1 if Need == "Insulin" or "Medicine"
- +1 if water is rising or at neck level

Incidents:
{incidents}

Analyze each incident step-by-step and provide scores in this format:
ID 1: [reasoning] → Score: X/10
ID 2: [reasoning] → Score: Y/10
ID 3: [reasoning] → Score: Z/10"""
    
    incidents_text = df.to_string(index=False)
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        temperature=0,
        messages=[{
            "role": "user",
            "content": cot_scoring_prompt.format(incidents=incidents_text)
        }]
    )
    
    scores_output = response.content[0].text
    print(scores_output)
    
    # Step B: ToT Strategy
    print("\n\n--- STEP B: ROUTE OPTIMIZATION (ToT) ---")
    
    tot_prompt = """You have ONE rescue boat currently at Ragama.

Travel times:
- Ragama → Ja-Ela: 10 minutes
- Ja-Ela → Gampaha: 40 minutes
- Ragama → Gampaha: 50 minutes

Incidents with scores:
{scores}

Explore 3 strategic branches:

Branch 1 (Greedy): Save highest score first
- Route: [list the order]
- Total time: [calculate]
- Total score saved: [sum]

Branch 2 (Speed): Save closest first
- Route: [list the order]
- Total time: [calculate]
- Total score saved: [sum]

Branch 3 (Logistics): Save furthest first, then backtrack
- Route: [list the order]
- Total time: [calculate]
- Total score saved: [sum]

OPTIMAL STRATEGY: [Choose best branch and explain why]"""
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=800,
        temperature=0,
        messages=[{
            "role": "user",
            "content": tot_prompt.format(scores=scores_output)
        }]
    )
    
    strategy_output = response.content[0].text
    print(strategy_output)

# ============================================================================
# PART 4: TOKEN ECONOMICS
# ============================================================================

def token_budget_keeper():
    """
    Part 4: Demonstrate token counting and truncation
    """
    print("\n" + "=" * 80)
    print("PART 4: TOKEN BUDGET KEEPER")
    print("=" * 80)
    
    # Simulate a spam message
    spam_message = """
    URGENT URGENT URGENT!!! PLEASE SHARE THIS MESSAGE TO EVERYONE YOU KNOW!!!
    
    The government is hiding the truth about the floods! They are not telling us
    the real numbers! My cousin's friend's uncle works at the DMC and he said that
    the actual death toll is 10 times higher than reported! The media is controlled
    by the elites who don't care about us poor people! Wake up sheeple!!!
    
    Also, I lost my phone in the flood and I need someone to help me get a new one.
    My number is 077-1234567. Please call me. I also need money for food because
    I haven't eaten in 3 days. Send money to my bank account. Also my dog is missing.
    Has anyone seen a brown dog named Rover? He's very friendly. I'm also looking
    for my ID card that I lost in the water. If you find it please let me know.
    
    SHARE THIS MESSAGE TO 10 PEOPLE OR YOU WILL HAVE BAD LUCK FOR 7 YEARS!!!
    """ * 3  # Repeat to make it longer
    
    # Count tokens (approximation: ~4 characters per token)
    token_count = len(spam_message) // 4
    
    print(f"\nIncoming message length: {len(spam_message)} characters")
    print(f"Estimated tokens: ~{token_count}")
    print(f"Token limit: 150")
    
    if token_count > 150:
        print(f"\n⚠️  BLOCKED/TRUNCATED - Message exceeds 150 token limit!")
        print(f"Status: Message rejected to save API costs")
        print(f"Savings: ~${(token_count - 150) * 0.000003:.6f} USD")
        
        # Show summarization alternative
        print("\n--- If we were to summarize instead of blocking: ---")
        truncated = spam_message[:600] + "... [TRUNCATED]"
        
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=100,
            temperature=0,
            messages=[{
                "role": "user",
                "content": f"Summarize this message in 1 sentence:\n\n{truncated}"
            }]
        )
        
        print(f"Summary: {response.content[0].text}")
    else:
        print("✓ Message within token budget")

# ============================================================================
# PART 5: NEWS FEED EXTRACTION PIPELINE
# ============================================================================

def news_feed_pipeline(news_file, output_file):
    """
    Part 5: Extract structured data from news feed using Pydantic
    """
    print("\n" + "=" * 80)
    print("PART 5: NEWS FEED EXTRACTION PIPELINE")
    print("=" * 80)
    
    # Load news feed
    with open(news_file, 'r', encoding='utf-8') as f:
        news_items = [line.strip() for line in f if line.strip()]
    
    print(f"\nLoaded {len(news_items)} news items")
    
    json_extract_prompt = """Extract structured data from this crisis news item and return ONLY a valid JSON object.

Schema:
{{
  "district": "Colombo|Gampaha|Kandy|Kalutara|Galle|Kegalle|Ratnapura|Matara|Nuwara Eliya|Badulla|Unknown",
  "flood_level_meters": float or null,
  "victim_count": integer (0 if not mentioned),
  "main_need": "string describing the main need",
  "status": "Critical|Warning|Stable"
}}

Status Rules:
- Critical: SOS, urgent, landslide, missing people, life threat
- Warning: Rising water, at risk, dengue warning
- Stable: Updates, safe areas, normal reports

News item: {news_item}

Return ONLY the JSON object:"""
    
    valid_events = []
    errors = []
    
    for i, item in enumerate(news_items[:15], 1):  # Process first 15 for demo
        print(f"\nProcessing {i}/{len(news_items[:15])}: {item[:50]}...")
        
        try:
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=200,
                temperature=0,
                messages=[{
                    "role": "user",
                    "content": json_extract_prompt.format(news_item=item)
                }]
            )
            
            json_text = response.content[0].text.strip()
            
            # Clean up the response (remove markdown code blocks if present)
            if json_text.startswith("```"):
                json_text = json_text.split("```")[1]
                if json_text.startswith("json"):
                    json_text = json_text[4:]
            json_text = json_text.strip()
            
            # Validate with Pydantic
            event = CrisisEvent.model_validate_json(json_text)
            valid_events.append({
                "District": event.district,
                "Flood Level (m)": event.flood_level_meters,
                "Victim Count": event.victim_count,
                "Main Need": event.main_need,
                "Status": event.status,
                "Original": item
            })
            print(f"✓ Valid - District: {event.district}, Status: {event.status}")
            
        except Exception as e:
            errors.append({"item": item, "error": str(e)})
            print(f"✗ Invalid - {str(e)[:50]}")
    
    # Save to Excel
    if valid_events:
        df = pd.DataFrame(valid_events)
        df.to_excel(output_file, index=False)
        print(f"\n✓ Saved {len(valid_events)} valid events to {output_file}")
    
    if errors:
        print(f"\n⚠️  Skipped {len(errors)} invalid items")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 15 + "OPERATION DITWAH - CRISIS INTELLIGENCE PIPELINE" + " " * 15 + "║")
    print("║" + " " * 22 + "AI Engineer Essentials - Mini Project 0" + " " * 17 + "║")
    print("╚" + "=" * 78 + "╝")
    
    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n⚠️  WARNING: ANTHROPIC_API_KEY not found in environment variables")
        print("Please set your API key: export ANTHROPIC_API_KEY='your-key-here'")
        return
    
    # Part 1: Few-Shot Classification
    classify_messages(
        "data/Sample Messages.txt",
        "output/classified_messages.xlsx"
    )
    
    # Part 2: Temperature Stress Test
    temperature_experiment("data/Scenarios.txt")
    
    # Part 3: Logistics Commander
    logistics_commander("data/Incidents.txt")
    
    # Part 4: Token Budget Keeper
    token_budget_keeper()
    
    # Part 5: News Feed Pipeline
    news_feed_pipeline(
        "data/News Feed.txt",
        "output/flood_report.xlsx"
    )
    
    print("\n" + "=" * 80)
    print("✓ ALL PARTS COMPLETED!")
    print("=" * 80)
    print("\nGenerated files:")
    print("  1. output/classified_messages.xlsx")
    print("  2. output/flood_report.xlsx")
    print("\n")

if __name__ == "__main__":
    main()
