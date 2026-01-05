#!/usr/bin/env python3
"""
Rose Glass Consultancy - HNW Concierge Example

Demonstrates the High-Net-Worth concierge module for translating
communications from clients whose life is its own source of revenue.
"""

import sys
sys.path.insert(0, '..')

from src.hnw import (
    ConciergeGlass,
    HNWClientProfile,
    ConciergeContext
)


def run_hnw_scenarios():
    """Demonstrate various HNW client scenarios"""
    
    print("=" * 70)
    print("ROSE GLASS CONSULTANCY - HNW Concierge Scenarios")
    print("=" * 70)
    
    concierge = ConciergeGlass()
    
    scenarios = [
        {
            "name": "Legacy Steward - Routine Estate",
            "profile": HNWClientProfile.LEGACY_STEWARD,
            "context": ConciergeContext.ESTATE_MANAGEMENT,
            "relationship": 0.9,  # Very established
            "message": "The usual for Thanksgiving at the Vineyard. 14 this year."
        },
        {
            "name": "Founder Creator - Urgent Travel",
            "profile": HNWClientProfile.FOUNDER_CREATOR,
            "context": ConciergeContext.TRAVEL_LOGISTICS,
            "relationship": 0.7,
            "message": "Deal closing in Singapore. Need to be there Thursday. Make it happen."
        },
        {
            "name": "Privacy Guardian - Sensitive Family",
            "profile": HNWClientProfile.PRIVACY_GUARDIAN,
            "context": ConciergeContext.FAMILY_DYNAMICS,
            "relationship": 0.85,
            "message": "My daughter. The situation we discussed. Keep this between us."
        },
        {
            "name": "Performance Elite - Crisis",
            "profile": HNWClientProfile.PERFORMANCE_ELITE,
            "context": ConciergeContext.CRISIS_RESPONSE,
            "relationship": 0.8,
            "message": "Photos are out. Need the team. Now. NOT the usual PR."
        },
        {
            "name": "Cultural Patron - Philanthropy",
            "profile": HNWClientProfile.CULTURAL_PATRON,
            "context": ConciergeContext.PHILANTHROPIC_STRATEGY,
            "relationship": 0.75,
            "message": """
            I've been thinking about our foundation's direction. The museum 
            partnership isn't delivering the community impact I hoped for. 
            Can we explore alternatives that might reach underserved youth more directly?
            """
        },
        {
            "name": "Global Nomad - Complex Logistics",
            "profile": HNWClientProfile.GLOBAL_NOMAD,
            "context": ConciergeContext.TRAVEL_LOGISTICS,
            "relationship": 0.6,
            "message": """
            Monaco next week, then Tokyo for the meeting, Dubai for 2 days, 
            back to London. The usual setup but need the G650 for the Tokyo leg.
            Also need someone who speaks Japanese for the meeting prep.
            """
        },
        {
            "name": "Dynastic Heir - Succession",
            "profile": HNWClientProfile.DYNASTIC_HEIR,
            "context": ConciergeContext.SUCCESSION_PLANNING,
            "relationship": 0.7,
            "message": """
            Father is stepping back sooner than we expected. The family office 
            transition needs to happen this quarter now. My siblings have opinions.
            I need someone who can help navigate this without it becoming a war.
            """
        },
        {
            "name": "Tech Oligarch - New Client",
            "profile": HNWClientProfile.TECH_OLIGARCH,
            "context": ConciergeContext.LIFESTYLE_CURATION,
            "relationship": 0.3,  # New relationship
            "message": """
            Just sold my third company. Taking a year off. Want to actually 
            experience things, not just optimize them. Where should I start?
            Budget is not a constraint. Time is.
            """
        }
    ]
    
    for scenario in scenarios:
        print(f"\n{'─' * 70}")
        print(f"Scenario: {scenario['name']}")
        print(f"{'─' * 70}")
        
        result = concierge.translate(
            text=scenario['message'],
            client_profile=scenario['profile'],
            context=scenario['context'],
            relationship_history=scenario['relationship']
        )
        
        print(f"\n📱 MESSAGE: {scenario['message'].strip()[:100]}...")
        
        print(f"\n🎯 TRANSLATION:")
        print(f"   Urgency: {result.urgency_translation.value.upper()}")
        print(f"   Discretion Level: {result.service_implications.discretion_requirements.level}")
        
        print(f"\n   Pattern Visibility:")
        vis = result.visibility
        print(f"     Ψ={vis['psi']:.2f}  ρ={vis['rho']:.2f}  q={vis['q']:.2f}  f={vis['f']:.2f}  τ={vis['tau']:.2f}  λ={vis['lambda']:.2f}")
        
        print(f"\n   Service Implications:")
        svc = result.service_implications
        print(f"     Action: {svc.action_required}")
        print(f"     Resources: {', '.join(svc.resources_needed[:3])}")
        
        if svc.discretion_requirements.requires_verbal_only:
            print(f"     ⚠️ VERBAL ONLY - No written documentation")
        
        print(f"\n   Trust Indicators:")
        trust = result.trust_indicators
        print(f"     Relationship Depth: {trust['relationship_depth']:.2f}")
        print(f"     Communication Compression: {trust['communication_compression']:.2f}")
        print(f"     Trust Circle Position: {trust['trust_circle_position']:.2f}")
        
        print(f"\n   Alternative Readings:")
        for reading in result.alternative_readings[:2]:
            print(f"     • [{reading['lens']}] {reading['interpretation'][:60]}...")
        
        print(f"\n   Confidence: {result.confidence:.0%}")


def demonstrate_urgency_spectrum():
    """Show how the same message is interpreted across urgency contexts"""
    
    print("\n" + "=" * 70)
    print("URGENCY SPECTRUM DEMONSTRATION")
    print("=" * 70)
    
    concierge = ConciergeGlass()
    
    message = "Need the house ready by Friday."
    
    contexts = [
        (ConciergeContext.ESTATE_MANAGEMENT, HNWClientProfile.LEGACY_STEWARD),
        (ConciergeContext.EVENT_ORCHESTRATION, HNWClientProfile.CULTURAL_PATRON),
        (ConciergeContext.CRISIS_RESPONSE, HNWClientProfile.PRIVACY_GUARDIAN),
    ]
    
    print(f"\nMessage: '{message}'\n")
    
    for context, profile in contexts:
        result = concierge.translate(
            message,
            client_profile=profile,
            context=context,
            relationship_history=0.8
        )
        
        print(f"  {profile.value} / {context.value}:")
        print(f"    → Urgency: {result.urgency_translation.value}")
        print(f"    → Action: {result.service_implications.action_required[:50]}...")
        print()


def demonstrate_discretion_levels():
    """Show how discretion requirements are assessed"""
    
    print("\n" + "=" * 70)
    print("DISCRETION ASSESSMENT DEMONSTRATION")
    print("=" * 70)
    
    concierge = ConciergeGlass()
    
    messages = [
        ("Standard request", "Please arrange the car for Tuesday morning."),
        ("Elevated discretion", "My attorney will be joining. Arrange a private room."),
        ("Maximum discretion", "The matter we discussed privately. Handle personally."),
        ("Compartmentalized", "Family situation. Not to be discussed with the London office.")
    ]
    
    for name, message in messages:
        result = concierge.translate(
            message,
            client_profile=HNWClientProfile.PRIVACY_GUARDIAN,
            context=ConciergeContext.FAMILY_DYNAMICS
        )
        
        disc = result.service_implications.discretion_requirements
        print(f"\n{name}:")
        print(f"  Message: '{message}'")
        print(f"  Level: {disc.level}")
        print(f"  Verbal Only: {disc.requires_verbal_only}")
        print(f"  Reputation Sensitivity: {disc.reputation_sensitivity:.2f}")
        print(f"  Family Sensitivity: {disc.family_sensitivity:.2f}")


if __name__ == "__main__":
    run_hnw_scenarios()
    demonstrate_urgency_spectrum()
    demonstrate_discretion_levels()
