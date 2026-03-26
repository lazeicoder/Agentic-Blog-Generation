from langgraph.graph import StateGraph, START, END
from src.llms.groqllm import GroqLLM
from src.states.blogstate import BlogState
from src.nodes.blognode import BlogNode

class GraphBuilder:
    def __init__(self, llm):
        self.llm = llm 
        self.graph = StateGraph(BlogState)

    def build_topic_graph(self):
        """
        This function builds the topic state of the graph.
        """

        self.blog_node_obj = BlogNode(self.llm)

        # Nodes
        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation", self.blog_node_obj.content_generation)
        
        # Edges
        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", END)

        return self.graph

    def build_language_graph(self):
        """
        This function builds the graph for blog generation with inputs: topic and language provided.
        """
        self.blog_node_obj = BlogNode(self.llm)

        # Nodes
        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation", self.blog_node_obj.content_generation)
        self.graph.add_node("french_translation", lambda state: self.blog_node_obj.translation({
            **state,
            "current_language": "french"
        })) 
        self.graph.add_node("spanish_translation", lambda state: self.blog_node_obj.translation({
            **state,
            "current_language": "spanish"
        }))
        self.graph.add_node("german_translation", lambda state: self.blog_node_obj.translation({
            **state,
            "current_language": "german"
        }))
        self.graph.add_node("route", self.blog_node_obj.route)
        
        # Edges
        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", "route")
        
        # Conditional Edges
        self.graph.add_conditional_edges(
            "route",
            self.blog_node_obj.route_decision,
            {
                "french": "french_translation",
                "spanish": "spanish_translation",
                "german": "german_translation"
            }
        )

        self.graph.add_edge("french_translation", END)
        self.graph.add_edge("spanish_translation", END)
        self.graph.add_edge("german_translation", END)

        return self.graph
    
    def setup_graph(self, usecase):
        if usecase == "topic":
            self.build_topic_graph()
        if usecase == "language":
            print("Language Block Executing!")
            self.build_language_graph()

        return self.graph.compile()
    

# Below code is for the Langsmith Studio 
llm = GroqLLM().get__llm()

# Getting the graph
graph_builder = GraphBuilder(llm)
graph = graph_builder.build_language_graph().compile()