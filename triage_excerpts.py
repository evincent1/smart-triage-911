"""SmartTriage911: lightly trimmed excerpts from the original DataCamp notebook.
Academic rule-based simulation. NOT for real emergency or clinical use. In an emergency, call 911.
Known unsafe gap: phrases outside the keyword list are labeled non-urgent, and negation is ignored."""
import matplotlib.pyplot as plt
import networkx as nx
import requests
from geopy.distance import geodesic
from IPython.display import display, clear_output


# --- Cell: triage decision graph (draws the flow; does not classify) -----------
def draw_triage_graph():
    G = nx.DiGraph()
    nodes = {
        "Start": ("Patient Input: Symptoms & Condition", "green"),
        "Eval1": ("Assess Severity\n(Critical/Urgent/Non-Urgent)", "yellow"),
        "Critical": ("CRITICAL: Immediate Emergency\nDispatch Emergency Services", "red"),
        "Urgent": ("URGENT: Requires Fast Response\nRecommend Urgent Care or ER", "yellow"),
        "Non-Urgent": ("NON-URGENT: Minor Condition\nSuggest Telehealth or PCP", "green"),
        "BiasCheck": ("Check for Bias in Decision-making", "yellow"),
        "Privacy": ("Ensure Privacy & Security Compliance", "yellow"),
        "FinalEval": ("Final Assessment & Recommendation", "green"),
    }
    edges = [("Start", "Eval1"), ("Eval1", "Critical"), ("Eval1", "Urgent"), ("Eval1", "Non-Urgent"),
             ("Critical", "BiasCheck"), ("Urgent", "BiasCheck"), ("Non-Urgent", "BiasCheck"),
             ("BiasCheck", "Privacy"), ("Privacy", "FinalEval")]
    for key, (label, color) in nodes.items():
        G.add_node(key, label=label, color=color)
    G.add_edges_from(edges)
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, labels={k: v[0] for k, v in nodes.items()},
            node_color=[v[1] for v in nodes.values()], arrows=True)
    plt.show()


# --- Cell: location and nearest sample resource --------------------------------
emergency_resources = {
    "General Hospital": (37.7749, -122.4194),
    "Fire Station 1": (37.7812, -122.4032),
    # the original holds three more sample resources
}


def get_user_location():
    response = requests.get('https://ipinfo.io/', timeout=5)  # sends your IP to a third party
    data = response.json()
    if 'loc' in data:
        lat, lon = map(float, data['loc'].split(','))
        return (lat, lon)
    return None


def find_nearest_resource(user_location):
    nearest = min(emergency_resources,
                  key=lambda x: geodesic(user_location, emergency_resources[x]).miles)
    return nearest, emergency_resources[nearest]


# --- Cell: keyword triage rules ------------------------------------------------
def triage_assessment():
    clear_output(wait=True)
    display("\n🔍 **SmartTriage911 - AI Triage Assessment**")  # original label; rules only, no model
    symptoms = input("Describe your symptoms: ").lower()

    if "chest pain" in symptoms or "unconscious" in symptoms:
        severity = "🚨 CRITICAL - CALL 911 IMMEDIATELY!"
    elif "fever" in symptoms or "dizziness" in symptoms:
        severity = "⚠️ URGENT - Visit ER or Urgent Care."
    else:
        severity = "✅ NON-URGENT - Consider a Telehealth Consultation."

    clear_output(wait=True)
    display(f"\n🔹 Triage Result: {severity}")
