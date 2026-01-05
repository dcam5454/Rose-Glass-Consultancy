#!/usr/bin/env python3
"""
Rose Glass Consultancy - Example Consulting Session

Demonstrates how to use Rose Glass for translating client communications
in a typical consulting engagement.
"""

import sys
sys.path.insert(0, '..')

from src.core import (
    RoseGlassConsultancy,
    ConsultingContext,
    PersonalityType
)
from src.enzymes import Metabolism


def run_consulting_session():
    """Demonstrate a full consulting session with multiple exchanges"""
    
    print("=" * 70)
    print("ROSE GLASS CONSULTANCY - Sample Consulting Session")
    print("=" * 70)
    
    # Initialize the Rose Glass
    glass = RoseGlassConsultancy(default_context=ConsultingContext.STRATEGIC_ADVISORY)
    
    # Initialize metabolism for deeper processing
    metabolism = Metabolism(default_lens="strategic_advisory")
    
    # Simulate a consulting engagement
    exchanges = [
        {
            "context": "Initial discovery call",
            "message": """
            Thanks for taking the time to meet. We're at a crossroads with our company.
            Revenue is up 40% but our infrastructure can't keep pace. The board wants 
            aggressive expansion but I'm worried we'll break something. What's your 
            experience with hypergrowth situations?
            """,
            "consulting_context": ConsultingContext.GROWTH_CATALYST,
            "personality_hint": None  # Let system detect
        },
        {
            "context": "Follow-up after initial analysis",
            "message": """
            I reviewed your preliminary assessment. The operational risks you identified
            are exactly what keeps me up at night. However, our investors are pushing hard.
            They want to see 3x growth in 18 months. Is that even realistic?
            """,
            "consulting_context": ConsultingContext.INVESTOR_RELATIONS,
            "personality_hint": PersonalityType.PRAGMATIC_EXECUTOR
        },
        {
            "context": "Crisis emerges mid-engagement",
            "message": """
            We have a problem. Our CTO just resigned. She knows everything about our 
            architecture. The board meeting is in 3 days. I need options NOW.
            """,
            "consulting_context": ConsultingContext.CRISIS_NAVIGATION,
            "personality_hint": None
        },
        {
            "context": "Post-crisis reflection",
            "message": """
            That was intense but we got through it. Your crisis framework really helped.
            Now I'm thinking about succession planning more broadly. We've never had a 
            real bench. What should we be thinking about for the long term?
            """,
            "consulting_context": ConsultingContext.STRATEGIC_ADVISORY,
            "personality_hint": PersonalityType.PHILOSOPHICAL_SAGE
        }
    ]
    
    for i, exchange in enumerate(exchanges, 1):
        print(f"\n{'─' * 70}")
        print(f"Exchange {i}: {exchange['context']}")
        print(f"{'─' * 70}")
        
        print(f"\n📩 CLIENT MESSAGE:")
        print(f"   {exchange['message'].strip()[:200]}...")
        
        # Translate through Rose Glass
        result = glass.translate(
            text=exchange['message'],
            context=exchange['consulting_context'],
            personality_hint=exchange['personality_hint']
        )
        
        print(f"\n🔮 ROSE GLASS TRANSLATION:")
        print(f"\n   Pattern Visibility:")
        vis = result.visibility.to_dict()
        print(f"     Ψ (Consistency): {vis['psi']:.2f}")
        print(f"     ρ (Wisdom):      {vis['rho']:.2f}")
        print(f"     q (Activation):  {vis['q']:.2f} → optimized: {vis['q_optimized']:.2f}")
        print(f"     f (Social):      {vis['f']:.2f}")
        print(f"     τ (Temporal):    {vis['tau']:.2f}")
        print(f"     λ (Ambiguity):   {vis['lambda']:.2f}")
        
        print(f"\n   Breathing Pattern: {result.visibility.breathing_pattern}")
        print(f"   Detected Personality: {result.personality_detected.value if result.personality_detected else 'Unclear'}")
        print(f"   Coherence Score: {vis['coherence']:.2f}")
        
        print(f"\n   Alternative Readings:")
        for reading in result.alternative_readings[:2]:
            print(f"     [{reading.lens_used}] {reading.interpretation[:80]}...")
        
        if result.intervention_signals:
            print(f"\n   ⚠️ Intervention Signals:")
            for signal in result.intervention_signals:
                print(f"     • {signal.signal_type}: {signal.recommendation[:60]}...")
        
        print(f"\n   Relationship Notes: {result.relationship_notes[:100]}...")
        print(f"   Confidence: {result.confidence:.0%}")
        
        # Also process through metabolism for deeper enzymatic analysis
        print(f"\n🧬 METABOLIC PROCESSING:")
        hormones = metabolism.metabolize(
            exchange['message'],
            lens=exchange['consulting_context'].value.replace('_', ' ')
        )
        
        status = metabolism.get_status()
        print(f"   Active Enzymes: {sum(status['enzymes'].values())}")
        print(f"   Threads Produced: {status['active_threads']}")
        
        if hormones:
            print(f"   Secreted Insights:")
            for h in hormones[:2]:
                print(f"     • [{h.hormone_type}] {h.message[:50]}...")
    
    # Final summary
    print(f"\n{'=' * 70}")
    print("SESSION SUMMARY")
    print(f"{'=' * 70}")
    print(f"\nExchanges analyzed: {len(exchanges)}")
    print(f"Metabolic cycles completed: {len(metabolism.cycle_history)}")
    print(f"Total threads processed: {metabolism.get_status()['active_threads']}")
    print(f"Total inferences generated: {metabolism.get_status()['active_inferences']}")
    
    print("\n" + "=" * 70)


def demonstrate_personality_detection():
    """Show how different communication styles are perceived"""
    
    print("\n" + "=" * 70)
    print("PERSONALITY DETECTION DEMONSTRATION")
    print("=" * 70)
    
    glass = RoseGlassConsultancy()
    
    samples = {
        "Analytical Driver": """
            Based on the data from Q3, we should see a 12% improvement if we 
            implement the three changes I outlined. Here's the analysis: 
            Option A yields 8% ROI, Option B yields 15% but carries more risk.
            I recommend Option B with the following risk mitigations...
        """,
        "Expressive Visionary": """
            Imagine if we could transform the entire industry! I've been thinking
            about this all weekend and I'm SO excited about the possibilities.
            We could be the ones who change everything. Let's dream big together!
        """,
        "Amiable Connector": """
            I really appreciate everyone's input on this. I want to make sure
            the whole team feels heard before we move forward. Maybe we could
            schedule a group discussion? I think consensus is important here.
        """,
        "Pragmatic Executor": """
            Let's cut to the chase - what do we need to do and when?
            Give me the action items and deadlines. We can refine later,
            but I need to see movement this week.
        """
    }
    
    for name, message in samples.items():
        result = glass.translate(message)
        detected = result.personality_detected
        
        print(f"\n{name}:")
        print(f"  Sample: '{message.strip()[:60]}...'")
        print(f"  Detected: {detected.value if detected else 'Unclear'}")
        print(f"  Match: {'✓' if detected and detected.value.replace('_', ' ').title() in name else '○'}")


if __name__ == "__main__":
    run_consulting_session()
    demonstrate_personality_detection()
