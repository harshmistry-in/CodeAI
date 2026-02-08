import streamlit as st
from code_manager import CodeManager


def main():
    st.set_page_config(
        page_title="Code Generator",
        page_icon="💻"
    )

    st.title("💻 Code Generator")

    st.subheader("Code Generation Settings")

    # ---- Core Settings ----
    programming_language = st.selectbox(
        "Programming Language",
        ["Python", "JavaScript", "TypeScript", "Go", "Java"],
        key="programming_language"
    )

    framework_or_stack = st.selectbox(
        "Framework / Stack",
        ["None", "FastAPI", "Django", "Flask", "Node.js", "React", "Spring Boot", "Other"],
        key="framework"
    )

    objective = st.selectbox(
        "Task",
        [
            "Generate Code",
            "Fix Issues",
            "Refactor Code",
            "Optimize Code",
            "Add Logging",
            "Write Tests",
            "Production Ready"
        ],
        key="objective"
    )

    coding_style = st.selectbox(
        "Coding Style",
        ["Simple", "Standard", "Clean Code", "PEP8", "Airbnb Style"],
        key="coding_style"
    )

    deployment_environment = st.selectbox(
        "Deployment Environment",
        ["Local", "Docker", "Kubernetes", "AWS", "GCP", "Azure"],
        key="deployment_env"
    )

    testing_requirements = st.selectbox(
        "Testing Requirements",
        [
            "No tests",
            "Basic unit tests",
            "Unit + integration tests",
            "Full test coverage"
        ],
        key="testing"
    )

    optimization_goal = st.selectbox(
        "Optimization Goal",
        ["None", "Maintainability", "Performance", "Scalability", "Readability"],
        key="optimization"
    )

    st.markdown("---")

    # ---- Code Input ----
    st.subheader("Code or Problem")

    input_code_or_context = st.text_area(
        "Paste Code or Describe Problem",
        height=300,
        key="input_code"
    )

    requirements = st.text_area(
        "Additional Requirements (Optional)",
        key="requirements"
    )

    st.markdown("---")

    # ---- Generate ----
    if st.button("🚀 Generate Code"):

        if not input_code_or_context.strip():
            st.warning("Code or problem description required!")
            st.stop()

        with st.spinner("Generating code..."):

            prompt_params = {
                "objective": objective,
                "programming_language": programming_language,
                "framework_or_stack": framework_or_stack,
                "input_code_or_context": input_code_or_context,
                "requirements": requirements,
                "coding_style": coding_style,
                "deployment_environment": deployment_environment,
                "testing_requirements": testing_requirements,
                "optimization_goal": optimization_goal,
            }

            manager = CodeManager()
            response = manager.generate_response(prompt_params)

            st.success("Code Generated!")
            st.code(response)

    st.markdown("---")
    st.caption("Built by Harsh Mistry")


if __name__ == "__main__":
    main()
