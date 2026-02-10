class PythonTool:
    """
    Simple Python execution tool.
    Executes safe Python code and returns output.
    """

    def run(self, code: str) -> str:
        try:
            local_vars = {}
            exec(code, {}, local_vars)
            return str(local_vars)
        except Exception as e:
            return f"Execution error: {e}"
