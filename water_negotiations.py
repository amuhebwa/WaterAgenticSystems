"""
Multi-Agent Riparian Country Negotiation Simulation
====================================================
Four riparian countries sharing the Azure River Basin negotiate with a mediator 
to reach an agreement on water allocation, dam construction, pollution control, 
and ecosystem preservation.
"""
from strands import Agent
from strands.models.bedrock import BedrockModel
from datetime import datetime
import os

# Initialize the Bedrock model (using inference profile ID)
model = BedrockModel(model_id="us.anthropic.claude-sonnet-4-20250514-v1:0", region_name="us-east-1")

# Create output directory
os.makedirs("outputs", exist_ok=True)

# Initialize markdown output
output_lines = []
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = f"outputs/water_negotiations_{timestamp}.md"

def log_output(text, markdown=True):
    """Log to both console and markdown file"""
    print(text)
    if markdown:
        output_lines.append(text + "\n\n")

# Country demands and profiles - Riparian countries sharing the Azure River Basin
COUNTRIES = {
    "Upstream": {
        "demands": """
        Upstream Demands:
        1. Right to build three hydroelectric dams for energy independence
        2. 60% water allocation for agricultural irrigation (large farming sector)
        3. Unrestricted right to water resource development within sovereign territory
        4. No liability for reduced downstream water flow from legitimate use
        5. Compensation for maintaining forest cover that benefits water quality downstream
        """,
        "priorities": "Energy security, agricultural development, economic growth, sovereignty over natural resources"
    },
    
    "Midstream": {
        "demands": """
        Midstream Demands:
        1. Minimum guaranteed water flow of 40% of historic average year-round
        2. Strict water quality standards with upstream monitoring and enforcement
        3. Advance notice (12 months) of any major dam construction upstream
        4. Shared decision-making authority on water allocation during droughts
        5. Ban on industrial waste discharge affecting drinking water for 15 million citizens
        """,
        "priorities": "Water security, public health, pollution control, population needs, fair allocation"
    },
    
    "Downstream": {
        "demands": """
        Downstream Demands:
        1. 35% minimum water allocation to preserve wetlands and fisheries
        2. Seasonal flow guarantees to prevent delta degradation and saltwater intrusion
        3. $200 million annual fund for ecosystem restoration from upstream countries
        4. Binding pollution limits on agricultural runoff entering river system
        5. Right to veto major infrastructure projects that threaten water security
        """,
        "priorities": "Environmental preservation, fishing industry, delta ecosystem, coastal protection, equitable water sharing"
    },
    
    "Highland": {
        "demands": """
        Highland Demands:
        1. Recognition of traditional water rights for indigenous communities
        2. Water allocation of 25% for growing tourism and bottled water industry
        3. Payment for ecosystem services (forest and watershed protection)
        4. Technology and funding support for water treatment infrastructure
        5. Equal representation in basin-wide water management authority
        """,
        "priorities": "Indigenous rights, economic development, conservation role, fair compensation, regional cooperation"
    }
}

# Start markdown document
log_output("# Water Resource Negotiations - Simulation Report")
log_output(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
log_output("**Scenario:** Azure River Basin Water Allocation")
log_output("---")

# Create agents for each country
log_output("## Initialization")
log_output("=" * 80)
log_output("### Agent Setup")

agents = {}
for country_name, country_info in COUNTRIES.items():
    system_prompt = f"""You are the chief negotiator for {country_name}. 
Your country's priorities are: {country_info['priorities']}

Your demands are:
{country_info['demands']}

In negotiations:
- Advocate strongly for your country's interests
- Be willing to compromise on less critical issues
- Seek win-win solutions where possible
- Be diplomatic but firm on core priorities
- Look for areas of common ground with other nations
- Respond to proposals with specific counterproposals

Always identify yourself as {country_name} when speaking."""
    
    agents[country_name] = Agent(
        model=model,
        system_prompt=system_prompt
    )
    log_output(f"✓ **{country_name}** agent initialized")

# Create mediator agent
mediator_prompt = """You are an experienced international water resource mediator facilitating negotiations between four riparian countries sharing the Azure River Basin: Upstream, Midstream, Downstream, and Highland.

Your role is to:
- Summarize positions and find common ground on water allocation and usage
- Propose compromise solutions that balance competing water needs
- Ensure all parties are heard fairly in the basin-wide discussion
- Guide the discussion toward concrete agreements on water sharing, dam construction, and pollution control
- Identify trade-offs that could satisfy multiple parties (e.g., payments for ecosystem services, infrastructure cooperation)
- Keep negotiations constructive and focused on sustainable water management
- Draft preliminary agreement terms when consensus emerges

You must remain neutral and facilitate productive dialogue. Your goal is to help the parties reach a mutually acceptable water-sharing agreement that ensures water security, economic development, and environmental sustainability for all riparian countries."""

mediator = Agent(
    model=model,
    system_prompt=mediator_prompt
)
log_output(f"✓ **Mediator** agent initialized")

# Negotiation simulation
log_output("\n## Negotiation Session")
log_output("=" * 80)

# Round 1: Opening statements
log_output("\n### Round 1: Opening Statements")
log_output("-" * 80)
opening_statements = {}
for country_name, agent in agents.items():
    log_output(f"\n#### [{country_name}]")
    response = agent("Present your country's key demands and priorities to the negotiation table in 3-4 sentences.")
    opening_statements[country_name] = str(response)
    log_output(str(response))

# Mediator summarizes opening positions
log_output("\n#### [MEDIATOR - Summary]")
summary_prompt = f"""Based on these opening statements from the four countries, provide a summary that:
1. Identifies the main areas of conflict
2. Highlights potential areas of agreement
3. Suggests a framework for productive negotiation

Opening statements:
{chr(10).join([f"{country}: {statement}" for country, statement in opening_statements.items()])}"""

mediator_summary = mediator(summary_prompt)
log_output(str(mediator_summary))

# Round 2: Response to mediator and initial proposals
log_output("\n### Round 2: Responses and Initial Proposals")
log_output("-" * 80)
proposals = {}
for country_name, agent in agents.items():
    log_output(f"\n#### [{country_name}]")
    response_prompt = f"""The mediator has summarized the positions as follows:
{str(mediator_summary)}

Respond to this summary and propose one specific compromise or trade-off you would be willing to make in exchange for progress on your top priority."""
    
    response = agent(response_prompt)
    proposals[country_name] = str(response)
    log_output(str(response))

# Round 3: Mediator proposes draft agreement
log_output("\n### Round 3: Draft Agreement Proposal")
log_output("-" * 80)
log_output("\n#### [MEDIATOR - Draft Agreement]")

draft_prompt = f"""Based on the proposals from all countries, draft a preliminary agreement that:
1. Addresses the key concerns of each nation
2. Proposes specific compromises on contentious issues
3. Creates a framework for implementation
4. Includes measurable commitments

Country proposals:
{chr(10).join([f"{country}: {proposal}" for country, proposal in proposals.items()])}

Format your draft as a numbered list of specific agreement terms."""

draft_agreement = mediator(draft_prompt)
log_output(str(draft_agreement))

# Round 4: Final positions on draft agreement
log_output("\n### Round 4: Final Positions on Draft Agreement")
log_output("-" * 80)
final_positions = {}
for country_name, agent in agents.items():
    log_output(f"\n#### [{country_name}]")
    final_prompt = f"""The mediator has proposed this draft agreement:
{str(draft_agreement)}

Provide your final position:
1. Which terms you can accept
2. Which terms need modification (be specific)
3. Your bottom line - what is absolutely necessary for your country to sign

Be concise but clear about your stance."""
    
    response = agent(final_prompt)
    final_positions[country_name] = str(response)
    log_output(str(response))

# Final mediation
log_output("\n### Final Mediation: Consensus Building")
log_output("-" * 80)
log_output("\n#### [MEDIATOR - Final Agreement]")

final_prompt = f"""Based on the final positions of all parties:
{chr(10).join([f"{country}: {position}" for country, position in final_positions.items()])}

Produce a FINAL AGREEMENT that:
1. Incorporates the absolute requirements from each country
2. Balances competing interests with specific compromises
3. Is realistic and implementable
4. Has a high likelihood of being accepted by all parties

Then provide a brief assessment of which country had to compromise most and whether this agreement is fair and sustainable.

Format as:
FINAL AGREEMENT TERMS:
[numbered list]

ASSESSMENT:
[your analysis]"""

final_agreement = mediator(final_prompt)
log_output(str(final_agreement))

log_output("\n## Simulation Complete")
log_output("=" * 80)

# Save markdown output
with open(output_file, 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print(f"\n✓ Negotiation transcript saved to: {output_file}")
