import os
from dotenv import load_dotenv

from logger import logger

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq


load_dotenv()


class CodeManager:
    def __init__(self):
        self.chat_groq = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.7,
            model="openai/gpt-oss-120b",
        )
        logger.info("CodeManager initialized with ChatGroq model.")

    def generate_response(self, prompt_params: dict) -> str:
        try:
            prompt_template = PromptTemplate(
                template="""
                    You are a senior software engineer and code reviewer. Your task is to analyze, improve, and generate production-ready code based on the following parameters.

                    The objective of this task is {objective}. The implementation should use {programming_language} and follow best practices suitable for {framework_or_stack} environments.

                    Analyze the provided code or input details: {input_code_or_context}. Identify bugs, performance issues, security risks, or design problems, and apply improvements according to the following requirements: {requirements}.

                    Refactor the solution to improve simplicity, maintainability, readability, and scalability while following this coding standard or style: {coding_style}.

                    Add appropriate logging, error handling, and defensive programming measures suitable for {deployment_environment}. Ensure the solution is production-ready.

                    Generate or improve unit and integration tests as specified: {testing_requirements}. Ensure edge cases and failure scenarios are covered.

                    Optimize the implementation based on this priority: {optimization_goal} (e.g., performance, scalability, maintainability, cost efficiency).

                    Provide the final output in well-structured Markdown format with clear sections.
                    
                    Return only the requested code output. Avoid adding explanations, commentary, or extra information unless explicitly requested by the user.

            """,
                input_variables=[
                    "objective",
                    "programming_language",
                    "framework_or_stack",
                    "input_code_or_context",
                    "requirements",
                    "coding_style",
                    "deployment_environment",
                    "testing_requirements",
                    "optimization_goal"
                    ],
            )
            logger.debug(
                f"Prompt template created with input variables: {prompt_template.input_variables}"
            )

            chain = prompt_template | self.chat_groq
            logger.info("Prompt chain created successfully.")

            response = chain.invoke({
                "objective": prompt_params.get("objective", ""),
                "programming_language": prompt_params.get("programming_language", ""),
                "framework_or_stack": prompt_params.get("framework_or_stack", ""),
                "input_code_or_context": prompt_params.get("input_code_or_context", ""),
                "requirements": prompt_params.get("requirements", ""),
                "coding_style": prompt_params.get("coding_style", ""),
                "deployment_environment": prompt_params.get("deployment_environment", ""),
                "testing_requirements": prompt_params.get("testing_requirements", ""),
                "optimization_goal": prompt_params.get("optimization_goal", ""),
            })

            logger.info("Response generated successfully.")
            return response.content

        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return "An error occurred while generating the response."
