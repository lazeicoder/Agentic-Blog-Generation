from src.states.blogstate import BlogState, Blog
from langchain_core.messages import SystemMessage, HumanMessage

class BlogNode:
    """
    A class representing a blog node in the blogging system. 
    """

    def __init__(self, llm):
        self.llm = llm 

    def title_creation(self, state: BlogState):
        """
        Creates a title for the blog post based on the given topic and language.
        """

        if "topic" in state and state["topic"]:
            prompt = """
                     You're and expert blog content creator and writer with 20+ years of experience in freelance writing.
                     Use Markdown format to create a catchy and engaging title for a blog post based on the {topic}.
                     It should be creative, unique, and attention-grabbing. And it should also be SEO friendly.
                    """ 
            
            system_message = prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)

            return {
                "blog": {
                    "title": response.content
                }
            }
        
    def content_generation(self, state: BlogState):
        """"""

        if "topic" in state and state["topic"]:
            system_prompt = """
                            You're and expert blog content creator and writer with 20+ years of experience in freelance writing.
                            Use Markdown format to create a catchy and engaging blog for a blog post based on the {topic}.
                            It should be very detailed, has a positive breakdown, creative, unique, and attention-grabbing. And it should also be SEO friendly.
                            """
            system_message = system_prompt.format(topic = state["topic"])
            response = self.llm.invoke(system_message)

            return {
                "blog": {
                    "title": state["blog"]["title"],
                    "content": response.content
                }
            }
        
    def translation(self, state: BlogState):
        """
        Translates the blog content into the specified language.
        """

        translation_prompt = """
                            You're a professional translator with 20+ years ofexpertise in translating blog content into different languages.
                            While translating, ensure that the original meaning, tone, and style of the blog are preserved.
                            Translate the following blog content into {current_language}. 
                            Adapt to the cultural nuances and preferences of the target audience appropriate for {current_language}.
                            
                            ORIGINAL BLOG CONTENT:
                            {blog_content}
                            """
        print(state["current_language"])
        blog_content = state["blog"]["content"]
        messages = [
            HumanMessage(translation_prompt.format(
                current_language=state["current_language"],
                blog_content=blog_content
            ))
        ]

        translated_content = self.llm.with_structured_output(Blog).invoke(messages)

        return {
                "blog": {
                    "content": translated_content
                }
            }
        
    def route(self, state: BlogState):
        return {
            "current_language": state["current_language"]
        }
    
    def route_decision(self, state: BlogState):
        """
        Route the content to the respective translation language.
        """

        if state["current_language"] == "french":
            return "french"
        elif state["current_language"] == "spanish":
            return "spanish"
        elif state["current_language"] == "german":
            return "german"
        else:
            return state["current_language"]