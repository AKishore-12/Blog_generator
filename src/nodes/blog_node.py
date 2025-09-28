from langchain_core.messages import HumanMessage
from src.states.blogstate import BlogState
from src.states.blogstate import Blog

class BlogNode:
    '''
    A class to represent the blog node
    '''

    def __init__(self, llm):
        self.llm = llm
    
    def title_creation(self, state: BlogState):
        '''
        Create the title for the blog
        '''
        if "topic" in state and state["topic"]:
            prompt = '''
                    You are an expert blog content writer. Use Markdown formatting.
                    Generate a blog title for the {topic}. This title should be creative and SEO friendly. Provide me only one title alone.
                    '''
            
            system_message = prompt.format(topic=state['topic'])
            response = self.llm.invoke(system_message)
            return {"blog":{"title": response.content}}
    
    def content_generation(self, state: BlogState):
        '''
        Generate the content for the given topic
        '''
        if "topic" in state and state["topic"]:
            prompt = '''
                    You are an expert blog content writer. Use Markdown formatting.
                    Generate a detailed blog Content with detailed breakdown for the {topic}. It should be creative and SEO friendly.
                    '''
            system_message = prompt.format(topic=state['topic'])
            response = self.llm.invoke(system_message)
            return {"blog":{"title": state["blog"]["title"], "content": response.content}}
    
    def translation(self, state: BlogState):
        '''
        Translate the content of the specified language
        '''
        translation_prompt = """
        Translate the following content into {specified_language}.
        - Maintain the original tone, style, and formatting.
        - Adapt cultural references and idioms to be appropriate for {specified_language}.
        Schema:
        Blog = {{
        "title": string,   // plain text only, no formatting
        "content": string  // translated blog content, formatting allowed
        }}
        ORIGINAL CONTENT:
        Title: {blog_title}
        content:
        {blog_content}

        """
        blog_content = state['blog']['content']
        blog_title = state['blog']['title']
        messages = [
            HumanMessage(translation_prompt.format(specified_language=state["specified_language"], blog_title=blog_title,blog_content=blog_content))
        ]
        translation_content = self.llm.with_structured_output(Blog).invoke(messages)
        return {"blog":translation_content}
    
    def route(self, state: BlogState):
        return {"specified_language": state['specified_language']}
    
    def route_decision(self,state: BlogState):
        '''
        Route the content to the respective translation function.
        '''
        if state["specified_language"] == "tamil":
            return "tamil"
        elif state["specified_language"] == "french":
            return "tamil"
        else:
            return state['specified_language']
