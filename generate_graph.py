# generate_graph.py
from src.graph import compiled_workflow

try:
    # Yeh command aapke pure workflow ko visual image (PNG) me convert karegi
    graph_image = compiled_workflow.get_graph().draw_mermaid_png()
    
    with open("workflow_graph.png", "wb") as f:
        f.write(graph_image)
    print("✅ Success! 'workflow_graph.png' aapke folder me save ho gayi hai.")
except Exception as e:
    print(f"❌ Error: Image generate karne ke liye pygraphviz ya mermaid required ho sakta hai. Details: {e}")
    