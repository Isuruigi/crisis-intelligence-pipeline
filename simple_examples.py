"""
Simple Examples - Understanding the Core Concepts
Run this file to see each concept in isolation
"""

import anthropic
import os

# Check for API key
api_key = os.environ.get("ANTHROPIC_API_KEY")
if not api_key:
    print("⚠️  Please set ANTHROPIC_API_KEY environment variable first!")
    print("   export ANTHROPIC_API_KEY='your-key-here'")
    exit(1)

client = anthropic.Anthropic(api_key=api_key)

print("="*70)
print("CONCEPT DEMONSTRATIONS - Operation Ditwah")
print("="*70)

# ============================================================================
# EXAMPLE 1: Zero-Shot vs Few-Shot
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 1: Zero-Shot vs Few-Shot Learning")
print("="*70)

message = "We need milk powder for 10 babies at the temple"

# Zero-shot (no examples)
print("\n--- Zero-Shot (No Examples) ---")
zero_shot_prompt = f"""Classify this crisis message:
Message: "{message}"
Category: """

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=50,
    temperature=0,
    messages=[{"role": "user", "content": zero_shot_prompt}]
)
print(f"Result: {response.content[0].text}")

# Few-shot (with examples)
print("\n--- Few-Shot (With Examples) ---")
few_shot_prompt = f"""Classify crisis messages into: Rescue, Supply, Info, or Other

Examples:
"Trapped on roof" → Rescue
"Need water bottles" → Supply  
"River level at 9m" → Info
"Prayers for victims" → Other

Now classify:
"{message}" → """

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=50,
    temperature=0,
    messages=[{"role": "user", "content": few_shot_prompt}]
)
print(f"Result: {response.content[0].text}")
print("\n💡 Notice: Few-shot gives more consistent, formatted output!")

# ============================================================================
# EXAMPLE 2: Temperature Effects
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 2: Temperature Control")
print("="*70)

prompt = "Describe the color red in one sentence."

print("\n--- Temperature = 0.0 (Deterministic) ---")
for i in range(3):
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=50,
        temperature=0.0,
        messages=[{"role": "user", "content": prompt}]
    )
    print(f"Run {i+1}: {response.content[0].text[:60]}...")

print("\n--- Temperature = 1.0 (Creative) ---")
for i in range(3):
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=50,
        temperature=1.0,
        messages=[{"role": "user", "content": prompt}]
    )
    print(f"Run {i+1}: {response.content[0].text[:60]}...")

print("\n💡 Notice: Temp=0.0 gives SAME output, Temp=1.0 is CREATIVE!")

# ============================================================================
# EXAMPLE 3: Chain of Thought (CoT)
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 3: Chain of Thought Reasoning")
print("="*70)

# Without CoT
print("\n--- Without CoT (Direct Answer) ---")
direct_prompt = "Should we save a 75-year-old diabetic or a 30-year-old on a roof? Pick one."

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=100,
    temperature=0,
    messages=[{"role": "user", "content": direct_prompt}]
)
print(response.content[0].text)

# With CoT
print("\n--- With CoT (Step-by-Step) ---")
cot_prompt = """Who should we save first?
- Person A: 75 years old, diabetic, missed insulin dose
- Person B: 30 years old, on roof, water stable

Think step by step:
1. Evaluate immediate danger
2. Consider health conditions
3. Assess time sensitivity
4. Make recommendation"""

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=200,
    temperature=0,
    messages=[{"role": "user", "content": cot_prompt}]
)
print(response.content[0].text)
print("\n💡 Notice: CoT shows the REASONING, not just the answer!")

# ============================================================================
# EXAMPLE 4: Tree of Thought (ToT)
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 4: Tree of Thought (Multiple Strategies)")
print("="*70)

tot_prompt = """You have ONE rescue boat. Choose the order:
- Location A: 10 people, 50 minutes away
- Location B: 3 people, 10 minutes away
- Location C: 5 people, 30 minutes away

Explore 3 strategies:
Strategy 1 (Most people first): A → C → B
Strategy 2 (Closest first): B → C → A  
Strategy 3 (Balanced): C → B → A

Evaluate each:
- Strategy 1: Time=?, People=?
- Strategy 2: Time=?, People=?
- Strategy 3: Time=?, People=?

Best strategy and why:"""

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=400,
    temperature=0,
    messages=[{"role": "user", "content": tot_prompt}]
)
print(response.content[0].text)
print("\n💡 Notice: ToT explores MULTIPLE paths before deciding!")

# ============================================================================
# EXAMPLE 5: Token Counting
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 5: Token Economics")
print("="*70)

short_message = "Help! Trapped!"
long_message = "This is a very long message with lots of repeated text. " * 20

print(f"\nShort message: '{short_message}'")
print(f"Length: {len(short_message)} characters (~{len(short_message)//4} tokens)")
print("Status: ✓ Within budget")

print(f"\nLong message: '{long_message[:50]}...'")
print(f"Length: {len(long_message)} characters (~{len(long_message)//4} tokens)")
print("Status: ❌ BLOCKED - Exceeds 150 token limit!")
print(f"Cost saved: ~${(len(long_message)//4 - 150) * 0.000003:.6f} USD")

# ============================================================================
# EXAMPLE 6: Structured Output with JSON
# ============================================================================
print("\n" + "="*70)
print("EXAMPLE 6: Structured Output Extraction")
print("="*70)

news_item = "URGENT: 12 people missing after landslide in Kalutara. Rescue team needed."

json_prompt = f"""Extract structured data from this news item.
Return ONLY valid JSON:

News: "{news_item}"

JSON format:
{{
  "district": "string",
  "victim_count": number,
  "main_need": "string",
  "status": "Critical|Warning|Stable"
}}"""

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=150,
    temperature=0,
    messages=[{"role": "user", "content": json_prompt}]
)
print(response.content[0].text)
print("\n💡 Notice: Structured output is ready for database insertion!")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*70)
print("SUMMARY - Key Takeaways")
print("="*70)
print("""
1. Few-Shot Learning → Show examples to teach the model
2. Temperature → Use 0.0 for consistency, 1.0 for creativity
3. Chain of Thought → Force step-by-step reasoning
4. Tree of Thought → Explore multiple solution paths
5. Token Economics → Block spam to save costs
6. Structured Output → Extract clean data for databases

These concepts combine to create a robust crisis management system!
""")

print("="*70)
print("✓ Examples completed! Now you're ready for the full pipeline.")
print("="*70)
